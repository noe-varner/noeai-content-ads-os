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

  opt-vN-1.mp4 …   only with --options: the options of one graphic for the person to pick from
                   (clips become small .mp4 files, stills are copied as they are)

Options (the person asked for "three options" of one graphic):
      --options "<video folder>/graphics/options/option-1.webm" ".../option-2.webm" ".../option-3.webm" \
      --options-label "The title card at 0:12"
  The page then shows them side by side, numbered, each with a "Pick option N" button.

Many clips on one page (the Clipping Agent's Approve / Deny page):
  python3 review_page.py --clips "<recording folder>/clips/review/clips.json" \
      --out "<recording folder>/clips/review/page" --title "<recording title>" \
      --sub "6 rough cuts" --key <recording folder name>-clips --config reference/config.md
  clips.json is a list, in the order the person should see them. Each entry:
    {"id": "q4", "label": "Q4", "title": "...", "file": "<the rough cut>", "words": "<what is said>",
     "times": "0:41:12 to 0:41:58", "why": "...", "heads_up": "...", "score": "62 of 80", "round": 1}
  "id", "label", "title" and "file" are needed; "file" may be written from the folder clips.json is in.
  It writes <out>/page-1/ (and page-2/ ... when the clips do not fit one page): index.html plus a small
  copy of every clip. The rough cuts themselves are never changed. Built again, a clip stays on the page it
  was on (its decision is saved in that page's database); only new clips go on the last page or a new one. Add --local for a page that opens
  from the computer with no size limit (decisions are then copied into the chat, not saved).
  How it is published and read back: noeai-clipping/references/review-page.md.

Publish those files with the publish_files tool (see references/review-page.md).

--out is this script's own folder. It only ever holds the page files named above, plus the script's own
list of them (.noeai-review-page.json, never published). If it already holds anything the script cannot
show it made, or --out is a link, the script stops and deletes nothing. A new page is built in a hidden folder beside
--out and takes its place only when every file was made, so a build that fails leaves the last page as it was.

It never changes the input video. It runs on plain Python 3 on a Mac: it uses ffmpeg when it is
installed, and the Mac's own avconvert when it is not.
"""
import argparse, hashlib, html, json, os, re, shutil, struct, subprocess, sys, tempfile
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "review-page.html"
MAX_MB = 30.0          # one published file must stay under 32 MiB (about 33.5 MB); 30 leaves room
MAX_SECONDS = 240      # past this the copy gets too blurry to judge an edit; use the plain review file
CLIPS_TEMPLATE = TEMPLATE.parent / "clips-review-page.html"
PAGE_MAX_MB = 58.0     # every file sent in one publish call must fit in 64 MiB together; 58 leaves room
MAX_PAGES = 3          # more pages than this is more links than anyone wants: use --local instead
CLIP_AUDIO_KBPS = 64
CLIP_FLOOR_KBPS = 150  # picture kilobits a second below which a clip is too blurry even to judge a moment
CLIP_FAIR_KBPS = 450   # what a page is planned at; pages are split so clips stay about this sharp
DEFAULT_ACCENT = "#1d6fd8"
SYSTEM_FONT = 'system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'


def js(value):
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def run(cmd, fatal=True):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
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
    m = re.search(r"^## Editing style\s*$(.*?)(?=^## |\Z)", p.read_text(encoding="utf-8", errors="replace"), re.S | re.M)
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


OPTION_BG = "0x2b2e33"   # a neutral grey behind see-through graphics
CLIPS = (".webm", ".mov", ".mp4", ".m4v")
STILLS = (".png", ".jpg", ".jpeg")


def option_input(src):
    # libvpx reads the see-through layer of a .webm; ffmpeg's own VP9 reader drops it
    return (["-c:v", "libvpx-vp9"] if src.suffix.lower() == ".webm" else []) + ["-i", str(src)]


def option_rows(srcs, ffmpeg):
    """The rows that hold the graphic across see-through clips, so the page shows it large instead of
    as a small bar in a tall empty frame. None when any clip has no see-through layer."""
    top = bottom = None
    for src in srcs:
        r = subprocess.run([ffmpeg, "-v", "info", *option_input(src), "-vf", "alphaextract,cropdetect=limit=16:round=2:reset=0",
                            "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        found = re.findall(r"y1:(\d+) y2:(\d+)", r.stderr)
        if r.returncode != 0 or not found:
            return None
        y1, y2 = int(found[-1][0]), int(found[-1][1])
        top = y1 if top is None else min(top, y1)
        bottom = y2 if bottom is None else max(bottom, y2)
    return (top, bottom) if top is not None and bottom - top > 40 else None


def build_options(paths, out, v, ffmpeg):
    """Copy or convert each option into --out. Returns the page's list of {n, src, kind}."""
    srcs = [Path(p).expanduser().resolve() for p in paths]
    if not 2 <= len(srcs) <= 5:
        sys.exit("--options takes 2 to 5 files")
    for src in srcs:
        if not src.exists():
            sys.exit(f"missing option file {src}")
        if src.suffix.lower() not in CLIPS + STILLS:
            sys.exit(f"an option must be a clip ({', '.join(CLIPS)}) or a still ({', '.join(STILLS)}): {src.name}")
    clips = [s for s in srcs if s.suffix.lower() in CLIPS]
    see_through = [s for s in clips if s.suffix.lower() in (".webm", ".mov")]
    if see_through and not ffmpeg:
        sys.exit("see-through clips need ffmpeg to go on the page; give a still of each option instead, "
                 "or show the options as files (graphics.py sheet)")
    rows = option_rows(clips, ffmpeg) if ffmpeg and clips and len(see_through) == len(clips) else None
    items = []
    for i, src in enumerate(srcs, 1):
        ext = src.suffix.lower()
        if ext in STILLS:
            name = f"opt-v{v}-{i}{ext}"
            shutil.copyfile(src, out / name)
            items.append({"n": i, "src": name, "kind": "still"})
            continue
        name = f"opt-v{v}-{i}.mp4"
        if not ffmpeg:
            if ext != ".mp4":
                sys.exit(f"no ffmpeg on this computer, so {src.name} cannot go on the page; give an .mp4 or a still")
            shutil.copyfile(src, out / name)
        else:
            crop = ""
            if rows:
                y1 = max(0, rows[0] - 110)
                crop = f"crop=iw:min(ih-{y1}\\,{rows[1] + 110 - y1}):0:{y1},"
            graph = (f"[0:v]format=rgba,split[a][g];[a]drawbox=c={OPTION_BG}:t=fill:replace=1,format=rgb24[b];"
                     f"[b][g]overlay=0:0:format=auto,{crop}scale=540:-2,format=yuv420p[v]")
            run([ffmpeg, "-v", "error", "-y", *option_input(src), "-filter_complex", graph, "-map", "[v]", "-map", "0:a?",
                 "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-c:a", "aac", "-b:a", "96k",
                 "-movflags", "+faststart", str(out / name)])
        if size_mb(out / name) > MAX_MB:
            sys.exit(f"option {i} is over the size limit; make the clip shorter")
        items.append({"n": i, "src": name, "kind": "clip"})
    return items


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


# ---------------------------------------------------------------- the output folder

MADE_VIDEO = r"(index\.html|video-v\d+\.mp4|thumbs-v\d+\.jpg|opt-v\d+-\d+\.(mp4|png|jpe?g))"
MADE_CLIPS = r"(index\.html|clip-[a-z0-9-]+-r\d+\.(mp4|m4a))"
NOT_OURS_BUT_HARMLESS = (".DS_Store", "Thumbs.db", "desktop.ini")   # the computer's own notes about a folder


MARKER = ".noeai-review-page.json"     # this script's own list of the files it wrote into --out; never published


def out_folder(given):
    """--out as a full path. Looked at before any link is followed: --out itself may not be a link."""
    p = Path(os.path.abspath(Path(given).expanduser()))
    if p.is_symlink():
        sys.exit(f"--out {p} is a link to another folder, and this script only builds in a real folder of its own. Nothing was changed.")
    return p.parent.resolve() / p.name


def read_marker(out):
    """What this script wrote down the last time it built --out, or None."""
    p = out / MARKER
    if p.is_symlink() or not p.is_file():
        return None
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(d, dict) or d.get("made_by") != "review_page.py" or not isinstance(d.get("files"), list):
        return None
    return d


def write_marker(work, mode, files, pages=None):
    (work / MARKER).write_text(json.dumps({"made_by": "review_page.py", "mode": mode, "files": sorted(files),
                                           "pages": pages or {}}, indent=1), encoding="utf-8")


def foreign_in(folder, made, listed, prefix=""):
    """Names in a page folder that this script did not make. `listed` is the marker's own list of files,
    or None for a page from before the marker: that one must hold an index.html this script made."""
    found, names = [], []
    for p in sorted(folder.iterdir()):
        if p.name in NOT_OURS_BUT_HARMLESS or (not prefix and p.name == MARKER):
            continue
        names.append(p.name)
        if p.is_dir() or p.is_symlink() or not re.fullmatch(made, p.name):
            found.append(prefix + p.name + ("/" if p.is_dir() else ""))
        elif listed is not None and prefix + p.name not in listed:
            found.append(prefix + p.name + " (not on this page's own list of files)")
        elif p.name == "index.html":
            with open(p, encoding="utf-8", errors="replace") as fh:
                if "review_page.py" not in fh.read(6000):       # both templates name this script near the top
                    found.append(prefix + "index.html (a page this script did not make)")
    if listed is None and names and "index.html" not in names:
        found.append((prefix or "this folder") + " has no page this script made, only files that share its file names")
    return found


def foreign_files(out, clips_mode):
    """Everything in --out this script cannot show it made. Empty for an empty folder or a page it built."""
    marker = read_marker(out)
    listed = set(str(x) for x in marker["files"]) if marker else None
    foreign = []
    if marker is None and ((out / MARKER).exists() or (out / MARKER).is_symlink()):
        foreign.append(MARKER + " (unreadable)")
    if clips_mode:
        for p in sorted(out.iterdir()):
            if p.name in NOT_OURS_BUT_HARMLESS or p.name == MARKER:
                continue
            if p.is_dir() and not p.is_symlink() and re.fullmatch(r"page-\d+", p.name):
                foreign += foreign_in(p, MADE_CLIPS, listed, p.name + "/")
            else:
                foreign.append(p.name + ("/" if p.is_dir() else ""))
    else:
        foreign += foreign_in(out, MADE_VIDEO, listed)
    return foreign


def check_out(out, sources, clips_mode=False):
    """Stop, deleting nothing, unless --out is a folder this script may own: new, empty, or holding only
    a page it made before (its own list of files is there, or for an older page its own index.html)."""
    home = Path.home().resolve()
    for src in sources:
        if out == src.parent or out in src.parents:
            sys.exit("--out must be its own folder, not a folder that holds the video or the rough cuts. Nothing was changed.")
    if out == home or out in home.parents or out.parent == out:
        sys.exit(f"--out {out} is not a review page folder. Use <video folder>/export/review-page. Nothing was changed.")
    if out.is_symlink() or (out.exists() and not out.is_dir()):
        sys.exit(f"--out {out} is not a folder. Nothing was changed.")
    if not out.exists():
        return
    foreign = foreign_files(out, clips_mode)
    if foreign:
        more = f" and {len(foreign) - 5} more" if len(foreign) > 5 else ""
        sys.exit(f"--out {out} holds files this script did not make: {', '.join(foreign[:5])}{more}. "
                 "Nothing was deleted or changed. Give --out a folder of its own, for example "
                 "<video folder>/export/review-page, or move those files out first.")


def building_folder(out):
    """A hidden folder beside --out to build the new page in."""
    out.parent.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f".{out.name}.building-", dir=out.parent))
    os.chmod(work, 0o755)
    return work


def put_in_place(work, out, sources, clips_mode=False):
    """The finished build becomes --out. The page that was there is removed only after the new one is in.
    --out is looked at once more first: the build takes a while, and a file may have been put there since."""
    check_out(out, sources, clips_mode)
    aside = None
    if out.exists():
        aside = out.with_name(f".{out.name}.old-{os.getpid()}")
        os.rename(out, aside)
    try:
        os.rename(work, out)
    except OSError:
        if aside:
            os.rename(aside, out)       # put the last page back
        raise
    if aside:
        shutil.rmtree(aside, ignore_errors=True)


# ---------------------------------------------------------------- many clips on one page

def find_ffmpeg():
    """ffmpeg on this computer, or in the private tools folder the noeai-transcribe skill makes."""
    found = shutil.which("ffmpeg")
    if found:
        return found
    for sub in ("bin", "Scripts"):
        for name in ("ffmpeg", "ffmpeg.exe"):
            local = Path.home() / ".noeai-tools" / "venv" / sub / name
            if local.exists():
                return str(local)
    return None


def clip_facts(ffmpeg, path):
    """(seconds, width, height) read from ffmpeg's own report. Width and height are 0 for sound only."""
    report = subprocess.run([ffmpeg, "-hide_banner", "-i", str(path)], capture_output=True, text=True, errors="replace").stderr
    dur = 0.0
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", report)
    if m:
        dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    w = h = 0
    for line in report.splitlines():
        if "Video:" in line and "attached pic" not in line:
            found = re.search(r"(\d{2,5})x(\d{2,5})", line)
            if found:
                w, h = int(found.group(1)), int(found.group(2))
                break
    return dur, w, h


def encode_clip(ffmpeg, src, dst, kbps, w, h):
    """A small copy of one clip for the page. kbps is the most the picture may use."""
    cmd = [ffmpeg, "-v", "error", "-y", "-i", str(src)]
    if w and h:
        side = 720 if kbps >= 900 else 540 if kbps >= 400 else 360      # the shorter side of the picture
        scale = (f"scale=-2:'trunc(min(ih,{side})/2)*2'" if w >= h else f"scale='trunc(min(iw,{side})/2)*2':-2")
        cmd += ["-vf", scale + ",format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "27",
                "-maxrate", f"{kbps}k", "-bufsize", f"{kbps * 2}k"]
    else:
        cmd += ["-vn"]
    cmd += ["-c:a", "aac", "-b:a", f"{CLIP_AUDIO_KBPS}k", "-movflags", "+faststart", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if r.returncode != 0 or not dst.exists() or dst.stat().st_size < 500:
        sys.exit(f"could not make the page copy of {src.name}\n{r.stderr[-600:]}")


def clips_mode(a):
    ffmpeg = find_ffmpeg()
    if not ffmpeg:
        sys.exit("the program that cuts video (ffmpeg) is not on this computer, so the page copies cannot be made; "
                 "give the person the rough cuts as files instead")
    listing = Path(a.clips).expanduser().resolve()
    try:
        clips = json.loads(listing.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        sys.exit(f"could not read {listing}: {e}")
    if not isinstance(clips, list) or not clips:
        sys.exit("--clips must be a JSON list with at least one clip")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", a.key):
        sys.exit("--key may use letters, digits, dots, dashes and underscores only")
    seen = set()
    for c in clips:
        if not isinstance(c, dict):
            sys.exit("every clip is an object: {\"id\": ..., \"label\": ..., \"title\": ..., \"file\": ...}")
        missing = [f for f in ("id", "label", "title", "file") if not str(c.get(f) or "").strip()]
        if missing:
            sys.exit(f"clip {c.get('id', '?')}: missing {', '.join(missing)}")
        c["id"] = str(c["id"]).strip().lower()
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,30}", c["id"]) or c["id"] == "review":
            sys.exit(f"clip id {c['id']!r}: small letters, digits and dashes only, for example q4 or l1")
        if c["id"] in seen:
            sys.exit(f"clip id {c['id']} is used twice")
        seen.add(c["id"])
        src = Path(str(c["file"])).expanduser()
        src = src if src.is_absolute() else listing.parent / src
        if not src.exists():
            sys.exit(f"clip {c['id']}: no file at {src}")
        c["_src"] = src.resolve()
        c["_dur"], c["_w"], c["_h"] = clip_facts(ffmpeg, c["_src"])
        if c["_dur"] <= 0:
            sys.exit(f"clip {c['id']}: could not read its length")
        try:
            c["round"] = max(1, int(c.get("round") or 1))
        except (TypeError, ValueError):
            sys.exit(f"clip {c['id']}: round must be a whole number")

    out = out_folder(a.out)
    sources = [c["_src"] for c in clips] + [listing]
    check_out(out, sources, clips_mode=True)

    # Where each clip was the last time: this script's own list in --out, or for an older page the
    # review.json kept beside it. A clip stays on its page, because the person's Approve, Deny and note
    # for it are saved in that page's own database and do not move with the clip.
    before = {}
    marker = read_marker(out) if out.is_dir() else None
    if marker and isinstance(marker.get("pages"), dict):
        before = {str(k): v for k, v in marker["pages"].items() if isinstance(v, int) and not isinstance(v, bool) and v >= 1}
    if not before:
        try:
            kept = json.loads((out.parent / "review.json").read_text(encoding="utf-8-sig"))
            for n, pg in enumerate(kept.get("pages") or [], 1):
                for cid in pg.get("clips") or []:
                    before[str(cid).strip().lower()] = n
        except (OSError, ValueError, AttributeError, TypeError):
            before = {}

    # Which clips go on which page. A local page has no size limit, so everything goes on one.
    left_off, pages = [], []
    if a.local:
        pages = [list(clips)]
    else:
        fair = lambda c: c["_dur"] * (CLIP_FAIR_KBPS + CLIP_AUDIO_KBPS) / 8000        # megabytes at a fair sharpness
        least = lambda c: c["_dur"] * (CLIP_FLOOR_KBPS + CLIP_AUDIO_KBPS) / 8000
        fits = []
        for c in clips:
            if least(c) > MAX_MB:
                left_off.append({"id": c["id"], "label": c["label"], "file": str(c["_src"]),
                                 "why": f"{c['_dur'] / 60:.0f} minutes is too long for one page file"})
            else:
                fits.append(c)
        placed = [c for c in fits if c["id"] in before]
        pages = [[] for _ in range(max((before[c["id"]] for c in placed), default=0))]
        for c in placed:                              # a clip that was on a page stays on that page
            pages[before[c["id"]] - 1].append(c)
        for n, group in enumerate(pages, 1):
            if not group:
                sys.exit(f"page {n} would be left with no clips, and the pages after it would have to move up, away from "
                         "the decisions saved on them. Keep at least one of that page's clips in clips.json, or run again "
                         "with --local. Nothing was changed.")
            if sum(least(x) for x in group) > PAGE_MAX_MB:
                sys.exit(f"the clips on page {n} are now too long to fit on it together ({', '.join(str(x['label']) for x in group)}). "
                         "They are not moved to another page, because the person's decisions are saved on this one. "
                         "Make a recut shorter, or run again with --local. Nothing was changed.")
        for c in fits:                                # only new clips are placed: on the last page, or a new one
            if c["id"] in before:
                continue
            size = min(fair(c), MAX_MB)
            if pages and sum(min(fair(x), MAX_MB) for x in pages[-1]) + size <= PAGE_MAX_MB:
                pages[-1].append(c)
            else:
                pages.append([c])
        if len(pages) > MAX_PAGES:
            sys.exit(f"these clips need {len(pages)} pages, which is too many links. Run again with --local: "
                     "one page that opens from this computer, with the decisions copied into the chat")
        if not pages:
            sys.exit("every clip is too long for a page; give the person the files instead: "
                     + ", ".join(x["file"] for x in left_off))

    accent, on_accent, font = editing_style(a.config)
    accent = accent or DEFAULT_ACCENT
    on_accent = on_accent or readable_on(accent)
    if on_accent.lower() == accent.lower():
        on_accent = readable_on(accent)
    font_import = f"@import url('https://fonts.googleapis.com/css2?family={font.replace(' ', '+')}:wght@400;600;800&display=swap');" if font else ""
    font_stack = f'"{font}", {SYSTEM_FONT}' if font else SYSTEM_FONT
    template = CLIPS_TEMPLATE.read_text(encoding="utf-8")
    made = r"clip-[a-z0-9-]+-r\d+\.(mp4|m4a)"
    work = building_folder(out)
    try:
        report = build_clip_pages(a, pages, out, work, template, made, ffmpeg, accent, on_accent, font_import, font_stack)
        # a local page has no database, so it keeps the page each clip had online, for the next online build
        where = dict(before) if a.local else {c["id"]: n for n, group in enumerate(pages, 1) for c in group}
        write_marker(work, "clips", [f"page-{r['page']}/{f}" for r in report for f in r["files"]], where)
        put_in_place(work, out, sources, clips_mode=True)
    except BaseException:       # any stop, a failed copy included: the last page stays as it was
        shutil.rmtree(work, ignore_errors=True)
        raise

    print(json.dumps({
        "mode": "clips", "local": bool(a.local), "pages": report, "left_off": left_off,
        "open": str(out / "page-1" / "index.html") if a.local else None,
        "colours": "theirs" if accent != DEFAULT_ACCENT else "plain", "font": font or "plain", "key": a.key,
    }))


def build_clip_pages(a, pages, out, work, template, made, ffmpeg, accent, on_accent, font_import, font_stack):
    """Make every page's files in the building folder. Returns the report, with paths as they will be in --out."""
    report = []
    for n, group in enumerate(pages, 1):
        folder = work / f"page-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        names = {c["id"]: f"clip-{c['id']}-r{c['round']}." + ("mp4" if c["_w"] else "m4a") for c in group}
        last = out / f"page-{n}"        # the page that is there now, if any; it is not touched while building
        old = sorted(p.name for p in last.iterdir() if re.fullmatch(made, p.name)) if last.is_dir() else []
        total = sum(c["_dur"] for c in group)
        kbps = 2500 if a.local else int(min(1400, PAGE_MAX_MB * 8000 / total - CLIP_AUDIO_KBPS))
        for attempt in range(4):
            for c in group:
                mine = kbps if a.local else int(min(kbps, MAX_MB * 8000 / c["_dur"] - CLIP_AUDIO_KBPS))
                encode_clip(ffmpeg, c["_src"], folder / names[c["id"]], max(CLIP_FLOOR_KBPS, mine), c["_w"], c["_h"])
            sizes = [size_mb(folder / names[c["id"]]) for c in group]
            if a.local or (max(sizes) <= MAX_MB and sum(sizes) <= PAGE_MAX_MB):
                break
            kbps = max(CLIP_FLOOR_KBPS, int(kbps * 0.7))
        else:
            sys.exit(f"page {n} could not be brought under the size limit; run again with --local")

        data = {"key": a.key, "page": n, "pages": len(pages), "note": " ".join(a.note.split()), "local": bool(a.local),
                "clips": [{"id": c["id"], "label": str(c["label"]).strip(), "title": str(c["title"]).strip(),
                           "src": names[c["id"]], "kind": "clip" if c["_w"] else "sound",
                           "aspect": round(c["_w"] / c["_h"], 4) if c["_w"] and c["_h"] else 0,
                           "seconds": round(c["_dur"], 1), "round": c["round"],
                           **{k: str(c.get(k) or "").strip() for k in ("times", "words", "why", "heads_up", "score")}}
                          for c in group]}
        count = f"{len(group)} clip{'s' if len(group) != 1 else ''}"
        sub = a.sub or count
        if len(pages) > 1:
            sub += f" · page {n} of {len(pages)} ({', '.join(str(c['label']) for c in group)})"
        fill = {
            "{{TITLE}}": html.escape(f"{a.title} clips review"),
            "{{H1}}": html.escape(a.title),
            "{{SUB}}": html.escape(sub),
            "{{DATA}}": js(data),
            "{{ACCENT}}": accent,
            "{{ON_ACCENT}}": on_accent,
            "{{FONT_IMPORT}}": font_import,
            "{{FONT_STACK}}": font_stack,
        }
        found = set(re.findall(r"\{\{[A-Z0-9_]+\}\}", template))
        if found != set(fill):
            sys.exit(f"template placeholders {sorted(found)} don't match what the script fills {sorted(fill)}")
        (folder / "index.html").write_text(re.sub(r"\{\{[A-Z0-9_]+\}\}", lambda m: fill[m.group(0)], template),
                                           encoding="utf-8")
        files = ["index.html"] + [names[c["id"]] for c in group]
        report.append({"page": n, "out": str(last), "files": files, "clips": [c["id"] for c in group],
                       "mb": round(sum(sizes), 1), "largest_file_mb": round(max(sizes), 1), "picture_kbps": kbps,
                       "remove_on_republish": [x for x in old if x not in files]})
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", default="", metavar="JSON",
                    help="many clips on one page with Approve, Deny and a note each: the path to clips.json "
                         "(see the top of this file). Not used with --video")
    ap.add_argument("--note", default="", help="with --clips: the one thing to know before watching, one sentence")
    ap.add_argument("--local", action="store_true",
                    help="with --clips: a page that opens from this computer, with no size limit and nothing saved online")
    ap.add_argument("--video", default="", help="the review export for this version")
    ap.add_argument("--out", required=True, help="folder for the page files, e.g. <video folder>/export/review-page")
    ap.add_argument("--title", required=True, help="the card's title")
    ap.add_argument("--sub", default="", help="one line: the version and what changed")
    ap.add_argument("--key", required=True, help="a name for this video on the page, e.g. <video folder name>-hook1")
    ap.add_argument("--version", type=int, default=0)
    ap.add_argument("--beats", default="[]", help='JSON list of [seconds, "label"], one per visual change')
    ap.add_argument("--config", default="", help="path to reference/config.md, for the person's colours and font")
    ap.add_argument("--options", nargs="+", default=[], metavar="FILE",
                    help="2 to 5 options of ONE graphic for the person to pick from (clips or stills), in order 1, 2, 3")
    ap.add_argument("--options-label", default="", help='what the options are, e.g. "The title card at 0:12"')
    a = ap.parse_args()

    if a.clips:
        if a.video or a.options:
            sys.exit("--clips makes the many-clips page; leave out --video and --options")
        return clips_mode(a)
    if not a.video or not a.sub or not a.version:
        sys.exit("--video, --sub and --version are needed (or --clips for the many-clips page)")

    src = Path(a.video).expanduser().resolve()
    if not src.exists():
        sys.exit(f"missing {src}")
    out = out_folder(a.out)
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

    option_srcs = [Path(p).expanduser().resolve() for p in a.options]
    sources = [src] + option_srcs
    check_out(out, sources)
    v = a.version
    video, thumbs = f"video-v{v}.mp4", f"thumbs-v{v}.jpg"
    # copies this script made before: they leave with the old page, once the new one is in place
    # (the review exports themselves stay)
    old = sorted(p.name for p in out.iterdir() if p.name != "index.html" and re.fullmatch(MADE_VIDEO, p.name)) if out.exists() else []

    final, out = out, building_folder(out)      # build beside the page; it takes the page's place at the end
    try:
        result = build_video_page(a, src, out, v, video, thumbs, beats, dur, w, h, ffmpeg, avconvert, old)
        write_marker(out, "video", result["files"])
        put_in_place(out, final, sources)
    except BaseException:       # any stop, a failed copy included: the last page stays as it was
        shutil.rmtree(out, ignore_errors=True)
        raise
    result["out"] = str(final)
    print(json.dumps(result))


def build_video_page(a, src, out, v, video, thumbs, beats, dur, w, h, ffmpeg, avconvert, old):
    """Make every file of the page in the building folder `out`. Returns what main prints."""
    how = compress(src, out / video, dur, w, ffmpeg, avconvert)

    frames = min(10, max(3, round(4.5 * h / w))) if w and h else 0
    have_thumbs = False
    if ffmpeg and frames:
        ok = run([ffmpeg, "-v", "error", "-y", "-i", str(out / video), "-vf",
                  f"fps={frames}/{dur:.3f},scale=-2:160,tile={frames}x1", "-frames:v", "1", "-q:v", "4", str(out / thumbs)], fatal=False)
        have_thumbs = ok is not None and (out / thumbs).exists()
    if not have_thumbs:
        frames = 0     # the page works the number out and draws the strip from the video

    options = None
    if a.options:
        label = " ".join(a.options_label.split())
        if not label:
            sys.exit('--options needs --options-label, e.g. "The title card at 0:12"')
        items = build_options(a.options, out, v, ffmpeg)
        # The id names this set of options in the page's database. It carries the video's key, the version,
        # the label and a mark worked out from the option files themselves, so a pick made for another set
        # (another hook version, or new options under the same label) is never read as a pick for this one.
        mark = hashlib.sha1()
        for p in a.options:
            mark.update(Path(p).expanduser().resolve().read_bytes())
            mark.update(b"|")
        set_id = (re.sub(r"[^a-z0-9]+", "-", f"{a.key}-v{v}-{label}".lower()).strip("-")[:70].strip("-")
                  + "-" + mark.hexdigest()[:8])
        options = {"id": set_id, "label": label, "items": items}

    accent, on_accent, font = editing_style(a.config)
    accent = accent or DEFAULT_ACCENT
    on_accent = on_accent or readable_on(accent)
    if on_accent.lower() == accent.lower():
        on_accent = readable_on(accent)
    font_import = f"@import url('https://fonts.googleapis.com/css2?family={font.replace(' ', '+')}:wght@400;600;800&display=swap');" if font else ""
    font_stack = f'"{font}", {SYSTEM_FONT}' if font else SYSTEM_FONT

    page = TEMPLATE.read_text(encoding="utf-8")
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
        "{{OPTIONS}}": js(options),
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
    (out / "index.html").write_text(page, encoding="utf-8")

    files = ["index.html", video] + ([thumbs] if have_thumbs else []) + [i["src"] for i in (options or {}).get("items", [])]
    return {
        "out": str(out), "files": files, "duration": round(dur, 2), "video_mb": round(size_mb(out / video), 1),
        "made_with": how, "strip": "picture" if have_thumbs else "drawn by the page",
        "colours": "theirs" if accent != DEFAULT_ACCENT else "plain", "font": font or "plain",
        "video_key": f"{a.key}-v{v}",
        "options": {"id": options["id"], "count": len(options["items"])} if options else None,
        # every earlier version's files that could still be on the published page
        "remove_on_republish": sorted(set([n for i in range(1, v) for n in (f"video-v{i}.mp4", f"thumbs-v{i}.jpg")]
                                          + [n for n in old if n not in files])),
    }


if __name__ == "__main__":
    main()
