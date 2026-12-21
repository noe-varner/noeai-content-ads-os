#!/usr/bin/env python3
"""Build the files for a video's review page (one video, one version) from templates/review-page.html.

Usage
  python3 review_page.py --video "<video folder>/export/v2-review.mp4" \
      --out "<video folder>/export/review-page" --title "<card title>" \
      --sub "Version 2 · what changed, a few words" \
      --key <video folder name>-hook1 --version 2 \
      --beats '[[0,"Hook"],[3.8,"Screenshot"],[9,"Step 1"]]' \
      --config reference/config.md

Writes into --out (made if missing):
  index.html       the page, filled in
  video-vN.mp4     a smaller copy of the video, so the page loads on a phone and stays under the size limit
  thumbs-vN.jpg    the strip of pictures under the player (only when ffmpeg is on this Mac;
                   without it the page draws the strip from the video itself)

Publish those files with the publish_files tool (see references/review-page.md).
It never changes the input video. It runs on plain Python 3 on a Mac: it uses ffmpeg when it is
installed, and the Mac's own avconvert when it is not.
"""
import argparse, html, json, re, shutil, struct, subprocess, sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "review-page.html"
MAX_MB = 30.0          # one published file must stay under 32 MiB (about 33.5 MB); 30 leaves room
MAX_SECONDS = 240      # past this the copy gets too blurry to judge an edit; use the plain review file
DEFAULT_ACCENT = "#1d6fd8"
SYSTEM_FONT = 'system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'


def js(value):
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def run(cmd, fatal=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 and fatal:
        sys.exit(f"failed: {' '.join(cmd[:3])}...\n{r.stderr[-800:]}")
    return r.stdout if r.returncode == 0 else None


def mp4_duration(path):
    """Seconds, read from the file's own header (the mvhd box). Works for .mp4 and .mov with no tools."""
    with open(path, "rb") as f:
        def boxes(end):
            while f.tell() + 8 <= end:
                start = f.tell()
                size, kind = struct.unpack(">I4s", f.read(8))
                if size == 1:
                    size = struct.unpack(">Q", f.read(8))[0]
                elif size == 0:
                    size = end - start
                if size < 8:
                    return
                yield kind, start, size
                f.seek(start + size)
        end = Path(path).stat().st_size
        for kind, start, size in boxes(end):
            if kind != b"moov":
                continue
            f.seek(start + 8)
            for k2, s2, _ in boxes(start + size):
                if k2 != b"mvhd":
                    continue
                f.seek(s2 + 8)
                version = f.read(4)[0]
                if version == 1:
                    f.seek(16, 1)
                    scale, dur = struct.unpack(">IQ", f.read(12))
                else:
                    f.seek(8, 1)
                    scale, dur = struct.unpack(">II", f.read(8))
                return dur / scale if scale else 0.0
    return 0.0


def probe(src, ffprobe):
    """(seconds, width, height). Width and height are 0 when ffprobe is not installed."""
    if ffprobe:
        out = run([ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries",
                   "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", str(src)], fatal=False)
        if out:
            d = json.loads(out)
            st = (d.get("streams") or [{}])[0]
            w, h = int(st.get("width") or 0), int(st.get("height") or 0)
            rot = 0
            for sd in st.get("side_data_list") or []:
                rot = int(sd.get("rotation") or 0)
            if abs(rot) in (90, 270):
                w, h = h, w
            dur = float((d.get("format") or {}).get("duration") or 0)
            if dur > 0:
                return dur, w, h
    return mp4_duration(src), 0, 0


def editing_style(config):
    """The person's accent colour, the text colour on it, and their font, from '## Editing style'.
    Anything missing or unreadable comes back as None, and the page uses its plain defaults."""
    accent = on_accent = font = None
    if not config:
        return accent, on_accent, font
    p = Path(config).expanduser()
    if not p.exists():
        return accent, on_accent, font
    m = re.search(r"^## Editing style\s*$(.*?)(?=^## |\Z)", p.read_text(errors="replace"), re.S | re.M)
    if not m:
        return accent, on_accent, font
    hexc = r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b"
    for line in m.group(1).splitlines():
        low = line.lower()
        if "graphic colours" in low or "graphic colors" in low:
            a = re.search(r"\baccent\b[^#,;]*(" + hexc + ")", line, re.I)
            t = re.search(r"text on the accent[^#,;]*(" + hexc + ")", line, re.I)
            accent = a.group(1) if a else None
            on_accent = t.group(1) if t else None
        elif "graphic font" in low:
            name = re.sub(r"[^A-Za-z0-9 ]", "", line.split(":", 1)[-1]).strip()
            font = name if 1 < len(name) <= 40 else None
    return accent, on_accent, font


def readable_on(hex_colour):
    """Black or white, whichever is easier to read on the colour."""
    c = hex_colour.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    lum = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return "#000000" if lum > 0.4 else "#ffffff"


def size_mb(p):
    return p.stat().st_size / 1e6


def compress(src, dst, dur, w, ffmpeg, avconvert):
    """Make the page's copy of the video, under MAX_MB. Returns how it was made."""
    if ffmpeg:
        budget = int(MAX_MB * 8000 / dur) - 128              # kilobits a second left for the picture
        for attempt in range(3):
            kbps = max(300, min(4000, budget))
            vf = ["-vf", "scale=720:-2"] if (kbps < 2000 and (w == 0 or w > 720)) else []
            run([ffmpeg, "-v", "error", "-y", "-i", str(src), *vf, "-c:v", "libx264", "-preset", "medium",
                 "-pix_fmt", "yuv420p", "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps * 1.1)}k", "-bufsize", f"{kbps * 2}k",
                 "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)])
            if size_mb(dst) <= MAX_MB:
                return f"ffmpeg, {kbps} kbit/s" + (", 720 wide" if vf else "")
            budget = int(kbps * 0.85)
        sys.exit("could not get the video under the size limit; use the plain review file instead")
    if avconvert:
        for preset in ("Preset1280x720", "Preset960x540", "Preset640x480", "PresetMediumQuality"):
            ok = run([avconvert, "--source", str(src), "--preset", preset, "--output", str(dst), "--replace"], fatal=False)
            if ok is not None and dst.exists() and size_mb(dst) <= MAX_MB:
                return f"avconvert, {preset}"
        sys.exit("could not get the video under the size limit; use the plain review file instead")
    if src.suffix.lower() == ".mp4" and size_mb(src) <= MAX_MB:
        shutil.copyfile(src, dst)
        return "copied as it is"
    sys.exit("no ffmpeg or avconvert on this computer and the video is over the size limit; use the plain review file instead")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True, help="the review export for this version")
    ap.add_argument("--out", required=True, help="folder for the page files, e.g. <video folder>/export/review-page")
    ap.add_argument("--title", required=True, help="the card's title")
    ap.add_argument("--sub", required=True, help="one line: the version and what changed")
    ap.add_argument("--key", required=True, help="a name for this video on the page, e.g. <video folder name>-hook1")
    ap.add_argument("--version", required=True, type=int)
    ap.add_argument("--beats", default="[]", help='JSON list of [seconds, "label"], one per visual change')
    ap.add_argument("--config", default="", help="path to reference/config.md, for the person's colours and font")
    a = ap.parse_args()

    src = Path(a.video).expanduser().resolve()
    if not src.exists():
        sys.exit(f"missing {src}")
    out = Path(a.out).expanduser().resolve()
    if out == src.parent:
        sys.exit("--out must be its own folder, not the folder that holds the video")
    if a.version < 1:
        sys.exit("--version starts at 1")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", a.key):
        sys.exit("--key may use letters, digits, dots, dashes and underscores only")

    try:
        beats = json.loads(a.beats)
    except ValueError:
        beats = None
    if not isinstance(beats, list) or not all(
        isinstance(b, list) and len(b) == 2 and isinstance(b[0], (int, float)) and not isinstance(b[0], bool)
        and isinstance(b[1], str) for b in beats
    ):
        sys.exit('--beats must be a JSON list of [seconds, "label"] pairs')
    beats.sort(key=lambda b: b[0])

    ffmpeg, ffprobe, avconvert = shutil.which("ffmpeg"), shutil.which("ffprobe"), shutil.which("avconvert")
    dur, w, h = probe(src, ffprobe)
    if dur <= 0:
        sys.exit("could not read the video's length; use the plain review file instead")
    if dur > MAX_SECONDS:
        sys.exit(f"the video is {dur:.0f} s; the review page takes up to {MAX_SECONDS} s. Use the plain review file instead")

    out.mkdir(parents=True, exist_ok=True)
    v = a.version
    video, thumbs = f"video-v{v}.mp4", f"thumbs-v{v}.jpg"
    # copies this script made for earlier versions: off the page and off the disk (the review exports themselves stay)
    old = sorted(p.name for p in out.iterdir() if re.fullmatch(r"(video-v\d+\.mp4|thumbs-v\d+\.jpg)", p.name))
    for name in old:
        (out / name).unlink()

    how = compress(src, out / video, dur, w, ffmpeg, avconvert)

    frames = min(10, max(3, round(4.5 * h / w))) if w and h else 0
    have_thumbs = False
    if ffmpeg and frames:
        ok = run([ffmpeg, "-v", "error", "-y", "-i", str(out / video), "-vf",
                  f"fps={frames}/{dur:.3f},scale=-2:160,tile={frames}x1", "-frames:v", "1", "-q:v", "4", str(out / thumbs)], fatal=False)
        have_thumbs = ok is not None and (out / thumbs).exists()
    if not have_thumbs:
        frames = 0     # the page works the number out and draws the strip from the video

    accent, on_accent, font = editing_style(a.config)
    accent = accent or DEFAULT_ACCENT
    on_accent = on_accent or readable_on(accent)
    if on_accent.lower() == accent.lower():
        on_accent = readable_on(accent)
    font_import = f"@import url('https://fonts.googleapis.com/css2?family={font.replace(' ', '+')}:wght@400;600;800&display=swap');" if font else ""
    font_stack = f'"{font}", {SYSTEM_FONT}' if font else SYSTEM_FONT

    page = TEMPLATE.read_text()
    fill = {
        "{{TITLE}}": html.escape(f"{a.title} review"),
        "{{H1}}": html.escape(a.title),
        "{{SUB}}": html.escape(f"{a.sub} · {dur:.1f} s"),
        "{{VIDEO}}": video,
        "{{DUR}}": f"{dur:.2f}",
        "{{FRAMES}}": str(frames),
        # JSON is a valid JS literal; every "<" becomes \u003c so no value can close the script tag
        "{{THUMBS}}": js(thumbs if have_thumbs else ""),
        "{{BEATS}}": js(beats),
        "{{VIDEO_KEY}}": js(f"{a.key}-v{v}"),
        "{{ACCENT}}": accent,
        "{{ON_ACCENT}}": on_accent,
        "{{FONT_IMPORT}}": font_import,
        "{{FONT_STACK}}": font_stack,
    }
    # check the names on the untouched template, then fill in one pass so inserted text is never rescanned
    found = set(re.findall(r"\{\{[A-Z0-9_]+\}\}", page))
    if found != set(fill):
        sys.exit(f"template placeholders {sorted(found)} don't match what the script fills {sorted(fill)}")
    page = re.sub(r"\{\{[A-Z0-9_]+\}\}", lambda m: fill[m.group(0)], page)
    (out / "index.html").write_text(page)

    files = ["index.html", video] + ([thumbs] if have_thumbs else [])
    print(json.dumps({
        "out": str(out), "files": files, "duration": round(dur, 2), "video_mb": round(size_mb(out / video), 1),
        "made_with": how, "strip": "picture" if have_thumbs else "drawn by the page",
        "colours": "theirs" if accent != DEFAULT_ACCENT else "plain", "font": font or "plain",
        "video_key": f"{a.key}-v{v}",
        # every earlier version's files that could still be on the published page
        "remove_on_republish": [n for i in range(1, v) for n in (f"video-v{i}.mp4", f"thumbs-v{i}.jpg")],
    }))


if __name__ == "__main__":
    main()
