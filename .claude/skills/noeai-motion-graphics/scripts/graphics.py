#!/usr/bin/env python3
"""Check this computer for HyperFrames graphics, and render a starter graphic.

Plain Python 3, nothing else to install.

  python3 graphics.py check
      Says, in plain words, whether Node, Google Chrome and FFmpeg are on this
      computer. Installs nothing. Exit code 0 means all three are there.

  python3 graphics.py render pop-card --out "<the video's folder>/graphics" \
      --name card-1 --set title="Three calls a week" --set line="..." \
      --set bg=#101010 --set accent=#ffcc00 --set ink=#ffffff --set font=Inter
      Renders one starter to a see-through video with its sound.
      Add --seconds 4 to change how long it stays up.
      Add --format mov for a much bigger file with slightly crisper colour edges.

  python3 graphics.py options pop-card --out "<the video's folder>/graphics/options" \
      --set title="..." --set bg=#101010 ...
      Renders the same graphic in its three looks (option-1, option-2, option-3)
      and one picture, options.jpg, with the three side by side, numbered.

  python3 graphics.py sheet --out "<folder>" one.png two.png three.png
      Only the side-by-side picture, from any three stills or clips (used for
      options built inside ChatCut).

  python3 graphics.py save --name my-name-bar --source lower-third \
      --file "<the rendered or exported file>" --about "one line in their words" \
      --set name="..." --set bg=#101010 ...
      Copies a graphic the person liked into THEIR bank, reference/editing/graphics/,
      which an update never replaces. --source is a starter's name, a folder with an
      index.html, or one ChatCut .jsx file.

"render" and "options" also take a folder instead of a starter's name: a saved
graphic from the bank, or a copy of a starter you changed.

The first render downloads the HyperFrames tool (about 110 MB) through npx,
so the person must have said yes to that before you run it.
"""

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

# The HyperFrames version these starters were tested with. A newer one will
# probably work; this one is known to.
HYPERFRAMES = "hyperframes@0.10.59"
NODE_MAJOR_NEEDED = 22
# The longest one render may take, the first-time download of the tool included. Past this it is stopped.
RENDER_TIMEOUT_SECONDS = 900

STARTERS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hyperframes")

CHROME_PLACES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.join(os.environ.get("LOCALAPPDATA", ""), r"Google\Chrome\Application\chrome.exe"),
]


def first_line(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    text = (out.stdout or out.stderr).strip()
    return text.splitlines()[0] if text else ""


def find_chrome():
    for place in CHROME_PLACES:
        if place and os.path.isfile(place):
            return place
    for name in ("google-chrome", "google-chrome-stable"):
        found = shutil.which(name)
        if found:
            return found
    return None


def look():
    """Return what is on this computer: {name: (ok, detail)}."""
    found = {}

    node = first_line(["node", "--version"]) if shutil.which("node") else None
    if node is None:
        found["node"] = (False, "not on this computer")
    else:
        match = re.match(r"v?(\d+)", node)
        major = int(match.group(1)) if match else 0
        if major >= NODE_MAJOR_NEEDED and shutil.which("npx"):
            found["node"] = (True, node)
        elif major < NODE_MAJOR_NEEDED:
            found["node"] = (False, "%s is too old (version %d or newer is needed)" % (node, NODE_MAJOR_NEEDED))
        else:
            found["node"] = (False, "%s is here but its helper 'npx' is missing; reinstall Node" % node)

    chrome = find_chrome()
    found["chrome"] = (True, chrome) if chrome else (False, "not on this computer")

    have_ffmpeg = shutil.which("ffmpeg") and shutil.which("ffprobe")
    if have_ffmpeg:
        found["ffmpeg"] = (True, (first_line(["ffmpeg", "-version"]) or "ffmpeg").split(" Copyright")[0])
    else:
        found["ffmpeg"] = (False, "not on this computer")
    return found


def tool_downloaded():
    """The HyperFrames version already on this computer, or None. Looks, downloads nothing."""
    # A copy installed some other way does not count: the render runs the tested version through npx,
    # which only looks in its own store below.
    caches = [os.environ.get("npm_config_cache") or "", os.path.expanduser("~/.npm"),
              os.path.join(os.environ.get("LOCALAPPDATA", ""), "npm-cache")]
    wanted = HYPERFRAMES.split("@")[1]
    seen = None
    for cache in caches:
        base = os.path.join(cache, "_npx") if cache else ""
        if not base or not os.path.isdir(base):
            continue
        for entry in os.listdir(base):
            pkg = os.path.join(base, entry, "node_modules", "hyperframes", "package.json")
            try:
                with open(pkg, encoding="utf-8") as fh:
                    version = json.load(fh).get("version")
            except (OSError, ValueError):
                continue
            if version == wanted:
                return version
            seen = seen or version
    return ("%s (an older copy; the tested one, %s, would be downloaded)" % (seen, wanted)) if seen else None


WHAT = {
    "node": (
        "Node",
        "a free program that runs the HyperFrames tool",
        "https://nodejs.org/en/download (pick the LTS installer and open it)",
    ),
    "chrome": (
        "Google Chrome",
        "the browser; HyperFrames opens it out of sight to draw each frame",
        "https://www.google.com/chrome/",
    ),
    "ffmpeg": (
        "FFmpeg",
        "a free program that turns the drawn frames and the sound into a video file",
        "https://ffmpeg.org/download.html (on a Mac with Homebrew: brew install ffmpeg)",
    ),
}


def cmd_check(_args):
    found = look()
    all_ok = True
    for key in ("node", "chrome", "ffmpeg"):
        name, what, link = WHAT[key]
        ok, detail = found[key]
        if ok:
            print("YES  %s (%s): %s" % (name, what, detail))
        else:
            all_ok = False
            print("NO   %s (%s): %s. Get it from %s" % (name, what, detail, link))
    tool = tool_downloaded()
    have_tool = bool(tool) and "older copy" not in tool
    if have_tool:
        print("YES  The HyperFrames tool itself: on this computer (%s)" % tool)
    else:
        print("NO   The HyperFrames tool itself: %s. It is free and about 110 MB; "
              "the first render downloads it, after the person says yes" % (tool or "not downloaded yet"))
    missing = [WHAT[k][0] for k in ("node", "chrome", "ffmpeg") if not found[k][0]]
    if all_ok:
        print("RESULT: ready. All three are here.")
    else:
        print("RESULT: not ready. Use ChatCut's built-in graphics instead, or install what is missing.")
    # The one line to give the person when they ask "do you have HyperFrames?"
    if all_ok and have_tool:
        print("ANSWER: Yes. HyperFrames is ready on this computer.")
    elif all_ok:
        print("ANSWER: Almost. The three programs it needs are here; the HyperFrames tool itself has not "
              "been downloaded yet (free, about 110 MB). Missing: the HyperFrames download.")
    else:
        print("ANSWER: Not yet. Missing: %s%s." % (", ".join(missing),
              "" if have_tool else ", and the HyperFrames download (free, about 110 MB)"))
    return 0 if all_ok else 1


def probe(path):
    """Return (has_see_through, has_sound) for a rendered file."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path],
        capture_output=True, text=True,
    )
    try:
        streams = json.loads(out.stdout).get("streams", [])
    except ValueError:
        return False, False
    see_through = False
    sound = False
    for s in streams:
        if s.get("codec_type") == "video":
            tags = {k.lower(): v for k, v in (s.get("tags") or {}).items()}
            if "a" in (s.get("pix_fmt") or "").split("p")[0] or tags.get("alpha_mode") == "1":
                see_through = True
        if s.get("codec_type") == "audio":
            sound = True
    return see_through, sound


def find_source(name):
    """A starter's folder, or any folder with an index.html (a saved graphic, a changed copy). None if neither."""
    as_folder = os.path.abspath(os.path.expanduser(name))
    if os.path.isfile(os.path.join(as_folder, "index.html")):
        return as_folder
    starter = os.path.normpath(os.path.join(STARTERS_DIR, name))
    if os.path.isfile(os.path.join(starter, "index.html")):
        return starter
    return None


def starter_names():
    return sorted(d for d in os.listdir(STARTERS_DIR) if os.path.isdir(os.path.join(STARTERS_DIR, d)))


def inside(folder, path):
    """True when path, with links followed, is inside folder."""
    folder, path = os.path.realpath(folder), os.path.realpath(path)
    try:
        return os.path.commonpath([folder, path]) == folder and path != folder
    except ValueError:      # different drives on Windows
        return False


def plain_name(name):
    """A file name with no folder in it: letters, digits, spaces, dots, dashes, underscores. None if it is not."""
    if not name or name != name.strip() or ".." in name or name.startswith("."):
        return None
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._-]{0,79}", name):
        return None
    return name


def cmd_render(args):
    starter = find_source(args.starter)
    if not starter:
        print("No starter or folder called '%s'. The starters are: %s" % (args.starter, ", ".join(starter_names())))
        return 2

    found = look()
    missing = [WHAT[k][0] for k in ("node", "chrome", "ffmpeg") if not found[k][0]]
    if missing:
        print("Cannot render: missing %s. Run 'check' for the links, or use ChatCut's built-in graphics." % ", ".join(missing))
        return 1

    values = {}
    for pair in args.set or []:
        if "=" not in pair:
            print("--set needs name=value, got: %s" % pair)
            return 2
        key, value = pair.split("=", 1)
        key = key.strip()
        if key in ("from", "to", "top"):
            try:
                number = float(value)
            except ValueError:
                print("%s must be a number, got: %s" % (key, value))
                return 2
            # Keep it exactly as typed (so 4.50 keeps its decimals on screen).
            values[key] = int(number) if number == int(number) and "." not in value else number
        else:
            values[key] = value

    out_dir = os.path.abspath(os.path.expanduser(args.out))
    name = plain_name(args.name or os.path.basename(starter))
    if not name:
        print("--name is a plain file name with no folders in it, such as card-1 (letters, digits, dashes). Got: %s"
              % (args.name or os.path.basename(starter)))
        return 2
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "%s.%s" % (name, args.format))
    if not inside(out_dir, out_file):
        print("That name would save outside %s, so nothing was rendered. Use a plain name such as card-1." % out_dir)
        return 2

    work = tempfile.mkdtemp(prefix="noeai-graphic-")
    try:
        project = os.path.join(work, os.path.basename(starter))
        shutil.copytree(starter, project, ignore=shutil.ignore_patterns("about.md", "still.jpg"))
        page = os.path.join(project, "index.html")
        with open(page, encoding="utf-8") as fh:
            html = fh.read()

        with_values = declared(html)
        unknown = [k for k in values if k not in with_values and k != "font"]
        if unknown:
            print("This starter has no setting called: %s. Its settings are: %s, font" % (", ".join(unknown), ", ".join(with_values)))
            return 2

        font = values.pop("font", None)
        if font:
            if not re.fullmatch(r"[A-Za-z0-9 ]{1,40}", font):
                print("font must be a plain family name such as Inter or Montserrat, got: %s" % font)
                return 2
            # The font is written into the page's styles, not passed as a setting:
            # HyperFrames only loads a font it can read in the styles before it renders.
            html, count = re.subn(r'font-family: "[^"]*", sans-serif; /\* FONT \*/',
                                  'font-family: "%s", sans-serif; /* FONT */' % font, html)
            if count != 1:
                print("Could not set the font in this starter.")
                return 2

        if args.seconds:
            if not 1.5 <= args.seconds <= 10:
                print("--seconds must be between 1.5 and 10.")
                return 2
            # The root and the graphic share one length; the sound keeps its own.
            html, count = re.subn(r'data-duration="[0-9.]+"', 'data-duration="%g"' % args.seconds, html)
            if count < 2:
                print("Could not set the length in this starter.")
                return 2

        with open(page, "w", encoding="utf-8") as fh:
            fh.write(html)

        env = dict(os.environ)
        env["HYPERFRAMES_BROWSER_PATH"] = found["chrome"][1]  # use their Chrome; no second browser download
        env["HYPERFRAMES_SKIP_SKILLS"] = "1"  # never install anything into their AI app from here
        env["HYPERFRAMES_NO_UPDATE_CHECK"] = "1"
        env.setdefault("HYPERFRAMES_NO_TELEMETRY", "1")  # no usage notes sent to the tool's makers

        # The full path, because on Windows the program is npx.cmd and a bare "npx" is not found.
        cmd = [
            shutil.which("npx") or "npx", "--yes", HYPERFRAMES, "render", project,
            "--format", args.format,
            "--variables", json.dumps(values),
            "--strict-variables",
            "--output", out_file,
        ]
        try:
            run = subprocess.run(cmd, env=env, cwd=project, capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", timeout=RENDER_TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired:
            print("The render was stopped after %d minutes without finishing (a stalled download is the usual cause). "
                  "Nothing was saved. Check the internet connection and try once more, or use ChatCut's built-in graphics."
                  % (RENDER_TIMEOUT_SECONDS // 60))
            return 1
        except OSError as err:
            print("HyperFrames could not be started (%s). Run 'check', or use ChatCut's built-in graphics." % err)
            return 1
        if run.returncode != 0 or not os.path.isfile(out_file):
            tail = "\n".join((run.stdout + "\n" + run.stderr).strip().splitlines()[-15:])
            print("The render failed. Last lines from HyperFrames:\n%s" % tail)
            return 1
    finally:
        shutil.rmtree(work, ignore_errors=True)

    see_through, sound = probe(out_file)
    size_kb = os.path.getsize(out_file) / 1024.0
    print("FILE: %s (%.0f KB)" % (out_file, size_kb))
    print("SEE-THROUGH BACKGROUND: %s" % ("yes" if see_through else "NO"))
    print("SOUND: %s" % ("yes" if sound else "NO"))
    if not see_through:
        print("Do not place this file: without a see-through background it would cover the video.")
        return 1
    return 0


# ---------- the side-by-side picture of the options ----------

SHEET_BG = "0x2b2e33"   # a neutral grey behind see-through graphics, so light and dark ones both show
SEGMENTS = {            # which strokes of a 7-stroke digit are lit: top, top-left, top-right, middle, bottom-left, bottom-right, bottom
    "1": "..R..R.", "2": "T.RML.B", "3": "T.RM.RB", "4": ".LRM.R.", "5": "TL.M.RB",
}


def digit_boxes(digit, x, y):
    """ffmpeg drawbox filters that draw one digit, 36 wide and 60 tall, at x, y. (No font needed.)"""
    lit = SEGMENTS[digit]
    strokes = [(0, 0, 36, 8), (0, 0, 8, 30), (28, 0, 8, 30), (0, 26, 36, 8), (0, 30, 8, 30), (28, 30, 8, 30), (0, 52, 36, 8)]
    return ["drawbox=x=%d:y=%d:w=%d:h=%d:color=white:t=fill" % (x + sx, y + sy, w, h)
            for on, (sx, sy, w, h) in zip(lit, strokes) if on != "."]


def length_of(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        return 0.0


def read_args(path, at=None):
    """How ffmpeg should open a clip or a still, at its middle unless told otherwise."""
    is_clip = os.path.splitext(path)[1].lower() in (".webm", ".mov", ".mp4", ".m4v")
    if is_clip and at is None:
        at = max(0.0, length_of(path) * 0.5)
    # libvpx reads the see-through layer of a .webm; ffmpeg's own VP9 reader drops it.
    decoder = ["-c:v", "libvpx-vp9"] if path.lower().endswith(".webm") else []
    return decoder + (["-ss", "%.3f" % at] if is_clip else []) + ["-i", path]


def still_from(path, dest, at=None, over=None):
    """One flat picture of a clip or a still, on a plain grey (or on the picture `over`). True if it was made."""
    if over:
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", over, *read_args(path, at), "-filter_complex",
               "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[b];"
               "[1:v]scale=1080:-2[g];[b][g]overlay=0:0:format=auto", "-frames:v", "1", "-q:v", "3", dest]
    else:
        # The grey is painted from the graphic's own frame, so the two always line up in time and size.
        cmd = ["ffmpeg", "-v", "error", "-y", *read_args(path, at), "-filter_complex",
               "[0:v]format=rgba,split[a][g];[a]drawbox=c=%s:t=fill:replace=1,format=rgb24[b];"
               "[b][g]overlay=0:0:format=auto" % SHEET_BG, "-frames:v", "1", "-q:v", "3", dest]
    run = subprocess.run(cmd, capture_output=True, text=True)
    return run.returncode == 0 and os.path.isfile(dest)


def bounds(files):
    """The top and bottom rows that hold the graphic in see-through files, so the sheet shows it large.
    None when any file has no see-through layer (then the whole frame is shown)."""
    top, bottom = None, None
    for f in files:
        run = subprocess.run(["ffmpeg", "-v", "info", *read_args(f), "-vf",
                              "alphaextract,cropdetect=limit=16:round=2", "-frames:v", "2", "-f", "null", "-"],
                             capture_output=True, text=True)
        found = re.findall(r"y1:(\d+) y2:(\d+)", run.stderr)
        if run.returncode != 0 or not found:
            return None
        y1, y2 = int(found[-1][0]), int(found[-1][1])
        top = y1 if top is None else min(top, y1)
        bottom = y2 if bottom is None else max(bottom, y2)
    return top, bottom


def make_sheet(files, out_dir, over=None, name="options.jpg"):
    """Side by side, numbered 1 to N. Returns the sheet's path, or None."""
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("No FFmpeg here, so no side-by-side picture. Show the files one by one instead.")
        return None
    if not 2 <= len(files) <= 5:
        print("The side-by-side picture takes 2 to 5 files.")
        return None
    work = tempfile.mkdtemp(prefix="noeai-sheet-")
    try:
        stills = []
        for i, f in enumerate(files, 1):
            dest = os.path.join(work, "s%d.png" % i)
            if not still_from(f, dest, over=over):
                print("Could not read %s for the side-by-side picture." % f)
                return None
            stills.append(dest)
        crop = ""
        if not over:
            b = bounds(files)
            if b and b[1] - b[0] > 40:
                y1, y2 = max(0, b[0] - 90), b[1] + 90
                crop = "crop=iw:min(ih-%d\\,%d):0:%d," % (y1, y2 - y1, y1)
        cell = 540
        parts, labels = [], []
        for i in range(len(stills)):
            parts.append("[%d:v]%sscale=%d:-2,pad=%d:ih+96:6:90:color=%s[c%d]" % (i, crop, cell - 12, cell, SHEET_BG, i))
            labels.append("[c%d]" % i)
        graph = ";".join(parts) + ";" + "".join(labels) + "hstack=inputs=%d[row]" % len(stills)
        draws = []
        for i in range(len(stills)):
            x = i * cell + 18
            draws.append("drawbox=x=%d:y=10:w=64:h=76:color=black:t=fill" % x)
            draws += digit_boxes(str(i + 1), x + 14, 18)
        graph += ";[row]" + ",".join(draws)
        dest = os.path.join(out_dir, name)
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for s in stills:
            cmd += ["-i", s]
        cmd += ["-filter_complex", graph, "-frames:v", "1", "-q:v", "3", dest]
        run = subprocess.run(cmd, capture_output=True, text=True)
        if run.returncode != 0 or not os.path.isfile(dest):
            print("Could not make the side-by-side picture:\n%s" % run.stderr[-600:])
            return None
        return dest
    finally:
        shutil.rmtree(work, ignore_errors=True)


def cmd_sheet(args):
    out_dir = os.path.abspath(os.path.expanduser(args.out))
    os.makedirs(out_dir, exist_ok=True)
    files = [os.path.abspath(os.path.expanduser(f)) for f in args.files]
    missing = [f for f in files if not os.path.isfile(f)]
    if missing:
        print("Missing: %s" % ", ".join(missing))
        return 2
    over = os.path.abspath(os.path.expanduser(args.over)) if args.over else None
    sheet = make_sheet(files, out_dir, over=over)
    if not sheet:
        return 1
    print("SHEET: %s (left to right: option 1 to %d)" % (sheet, len(files)))
    return 0


def cmd_options(args):
    """The same graphic in its three looks, plus the side-by-side picture."""
    source = find_source(args.starter)
    if not source:
        print("No starter or folder called '%s'. The starters are: %s" % (args.starter, ", ".join(starter_names())))
        return 2
    with open(os.path.join(source, "index.html"), encoding="utf-8") as fh:
        if "style" not in declared(fh.read()):
            print("'%s' has one look only. Make three by hand: copy its folder three times, change the layout "
                  "or the movement in each copy, render each with 'render <folder>', then run 'sheet'." % args.starter)
            return 2
    if any(pair.split("=", 1)[0].strip() == "style" for pair in args.set or []):
        print("Leave style out: 'options' renders looks 1, 2 and 3 for you.")
        return 2
    out_dir = os.path.abspath(os.path.expanduser(args.out))
    files = []
    for look in ("1", "2", "3"):
        one = argparse.Namespace(starter=args.starter, out=out_dir, name="option-%s" % look,
                                 set=list(args.set or []) + ["style=%s" % look], seconds=args.seconds, format=args.format)
        code = cmd_render(one)
        if code != 0:
            print("Option %s did not render, so there are no options to show yet." % look)
            return code
        files.append(os.path.join(out_dir, "option-%s.%s" % (look, args.format)))
    over = os.path.abspath(os.path.expanduser(args.over)) if args.over else None
    sheet = make_sheet(files, out_dir, over=over)
    print("OPTIONS: %s" % ", ".join(os.path.basename(f) for f in files))
    if sheet:
        print("SHEET: %s (left to right: option 1, 2, 3)" % sheet)
    return 0


# ---------- the person's own bank of saved graphics ----------

WORKSPACE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


def is_saved_graphic(path):
    """True for a folder `save` made: a real folder holding the about.md that `save` writes."""
    about = os.path.join(path, "about.md")
    if os.path.islink(path) or not os.path.isdir(path) or os.path.islink(about) or not os.path.isfile(about):
        return False
    try:
        with open(about, encoding="utf-8", errors="replace") as fh:
            text = fh.read(4000)
    except OSError:
        return False
    return "- Kind: " in text and "- Made from: " in text


def cmd_save(args):
    """Copy a graphic the person liked into reference/editing/graphics/<name>/ (theirs; an update never replaces it)."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", args.name):
        print("--name is a short name in small letters, digits and dashes, such as my-name-bar.")
        return 2
    about = " ".join(args.about.split())
    if not about:
        print("--about needs one line saying what the graphic is and when to use it.")
        return 2
    workspace = os.path.abspath(os.path.expanduser(args.workspace)) if args.workspace else WORKSPACE
    bank = os.path.join(workspace, "reference", "editing", "graphics")
    dest = os.path.join(bank, args.name)
    # The bank is a real folder inside this workspace. A link anywhere on the way to it, or in place of
    # the saved graphic, could send the save (and with --replace, a delete) to some other folder.
    step = workspace
    for part in ("reference", "editing", "graphics", args.name):
        step = os.path.join(step, part)
        if os.path.islink(step):
            print("'%s' is a link to somewhere else, not a real folder in this workspace, so nothing was saved or "
                  "replaced. Tell the person; the bank has to be a plain folder at reference/editing/graphics." % step)
            return 2
    if not inside(os.path.realpath(workspace), os.path.join(bank, "x")):
        print("The bank is not inside this workspace, so nothing was saved.")
        return 2
    if os.path.exists(dest) and not args.replace:
        print("There is already a saved graphic called '%s'. Pick another name, or add --replace if the person "
              "wants this one to take its place." % args.name)
        return 2

    src = os.path.abspath(os.path.expanduser(args.source))
    folder = find_source(args.source)
    if folder:
        kind, made_from = "HyperFrames", os.path.basename(folder)
    elif os.path.isfile(src) and src.lower().endswith((".jsx", ".tsx")):
        kind, made_from = "ChatCut built-in", os.path.basename(src)
    else:
        print("--source is a starter's name, a folder with an index.html, or one ChatCut .jsx file. Got: %s" % args.source)
        return 2
    shown = os.path.abspath(os.path.expanduser(args.file)) if args.file else None
    if shown and not os.path.isfile(shown):
        print("Missing: %s" % shown)
        return 2

    props = os.path.abspath(os.path.expanduser(args.properties)) if args.properties else None
    if props and not os.path.isfile(props):
        print("Missing: %s" % props)
        return 2
    if not inside(bank, dest):
        print("That name would save outside the bank, so nothing was saved.")
        return 2
    if os.path.exists(dest) and not is_saved_graphic(dest):
        print("reference/editing/graphics/%s is there but is not a graphic this script saved (it has no about.md "
              "of the kind `save` writes), so it was not replaced. Nothing was changed. Save under another name, "
              "or ask the person what that folder is." % args.name)
        return 2
    # Nothing that is being copied may sit in the folder that is being replaced, or in the way of it.
    for one in (folder or src, shown, props):
        if one and (os.path.realpath(one) == os.path.realpath(dest) or inside(dest, one) or inside(one, dest)):
            print("'%s' is the saved graphic '%s' itself, or inside it, so saving would copy it onto itself. "
                  "Nothing was changed. Save under another name, or give the files from somewhere else." % (one, args.name))
            return 2

    # Build the whole graphic beside the bank's copy first. The saved one is only replaced once the new one is complete.
    os.makedirs(bank, exist_ok=True)
    final = dest
    dest = tempfile.mkdtemp(prefix=".%s.new-" % args.name, dir=bank)
    try:
        if folder:
            shutil.copytree(folder, dest, ignore=shutil.ignore_patterns("about.md", "still.jpg"), dirs_exist_ok=True)
        else:
            os.chmod(dest, 0o755)
            shutil.copy2(src, os.path.join(dest, os.path.basename(src)))
            if props:
                shutil.copy2(props, os.path.join(dest, "properties.json"))

        have_still = False
        if shown and shutil.which("ffmpeg") and shutil.which("ffprobe"):
            have_still = still_from(shown, os.path.join(dest, "still.jpg"))
        elif shown and shown.lower().endswith((".jpg", ".jpeg")):
            shutil.copy2(shown, os.path.join(dest, "still.jpg"))
            have_still = True

        settings = []
        for pair in args.set or []:
            if "=" in pair:
                key, value = pair.split("=", 1)
                settings.append("- %s: %s" % (key.strip(), value.strip()))
        lines = ["# %s" % args.name, "", about, "",
                 "- Kind: %s" % kind, "- Made from: %s" % made_from,
                 "- Saved: %s" % datetime.date.today().isoformat(),
                 "- Picture: %s" % ("still.jpg" if have_still else "none (no FFmpeg, or no file given)"), ""]
        if settings:
            lines += ["## Settings it was saved with", "The words are examples from the video it came from: always "
                      "replace them with the words of the video you are editing.", ""] + settings + [""]
        lines += ["## Use it again", ""]
        if folder:
            lines += ["`python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py render reference/editing/graphics/%s "
                      "--out \"<the video's folder>/graphics\" --name <name> --set ...`" % args.name, ""]
        else:
            lines += ["Copy the `.jsx` file into the ChatCut project's `graphics` folder and add it as "
                      "`references/chatcut-graphics.md` step 2 says%s." % (", with `properties.json` here as its list" if args.properties else ""), ""]
        with open(os.path.join(dest, "about.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        if not os.path.isfile(os.path.join(dest, "about.md")):
            raise OSError("about.md was not written")
    except (OSError, shutil.Error) as err:
        shutil.rmtree(dest, ignore_errors=True)
        print("Could not save the graphic (%s). Nothing was changed%s." % (
            err, "; the saved '%s' is still there as it was" % args.name if os.path.exists(final) else ""))
        return 1
    except BaseException:       # stopped half way (Ctrl-C): leave no half-made folder in the bank
        shutil.rmtree(dest, ignore_errors=True)
        raise

    # Swap: move the old one aside, move the new one in, and only then remove the old one.
    aside = None
    try:
        if os.path.exists(final):
            aside = tempfile.mkdtemp(prefix=".%s.old-" % args.name, dir=bank)
            os.rmdir(aside)
            os.rename(final, aside)
        os.rename(dest, final)
    except OSError as err:
        if aside and os.path.exists(aside) and not os.path.exists(final):
            os.rename(aside, final)      # put the saved one back
        shutil.rmtree(dest, ignore_errors=True)
        print("Could not put the graphic in place (%s). The saved '%s' is as it was." % (err, args.name))
        return 1
    if aside:
        shutil.rmtree(aside, ignore_errors=True)
    print("SAVED: reference/editing/graphics/%s (%s%s)" % (args.name, kind, ", with a picture" if have_still else ", no picture"))
    return 0


def declared(html):
    """The ids of the settings a starter declares at its top."""
    match = re.search(r"data-composition-variables='(.*?)'", html, re.S)
    if not match:
        return []
    try:
        return [v["id"] for v in json.loads(match.group(1))]
    except (ValueError, KeyError, TypeError):
        return []


def main():
    parser = argparse.ArgumentParser(description="Check for, and render, HyperFrames starter graphics.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="say whether Node, Google Chrome and FFmpeg are here")
    render = sub.add_parser("render", help="render one starter to a see-through video")
    render.add_argument("starter", help="a starter's name (pop-card, counter, list-item, lower-third) or a folder with an index.html")
    render.add_argument("--out", required=True, help="the folder to save into (the video's graphics folder)")
    render.add_argument("--name", help="file name without its ending (default: the starter's name)")
    render.add_argument("--set", action="append", metavar="name=value", help="one setting; repeat for each")
    render.add_argument("--seconds", type=float, help="how long the graphic lasts (1.5 to 10)")
    render.add_argument("--format", choices=["webm", "mov"], default="webm", help="webm (small, default) or mov (large)")

    options = sub.add_parser("options", help="render one graphic in its three looks, plus a side-by-side picture")
    options.add_argument("starter", help="a starter's name, or a folder with an index.html that has a style setting")
    options.add_argument("--out", required=True, help="the folder to save into (the video's graphics/options folder)")
    options.add_argument("--set", action="append", metavar="name=value", help="one setting; repeat for each (not style)")
    options.add_argument("--seconds", type=float, help="how long the graphic lasts (1.5 to 10)")
    options.add_argument("--format", choices=["webm", "mov"], default="webm")
    options.add_argument("--over", help="a still of the person's video with no graphic on it, to show the options on")

    sheet = sub.add_parser("sheet", help="one side-by-side picture from 2 to 5 stills or clips")
    sheet.add_argument("files", nargs="+")
    sheet.add_argument("--out", required=True, help="the folder to save options.jpg into")
    sheet.add_argument("--over", help="a still of the person's video with no graphic on it")

    save = sub.add_parser("save", help="copy a graphic the person liked into their own bank")
    save.add_argument("--name", required=True, help="a short name, small letters and dashes")
    save.add_argument("--source", required=True, help="a starter's name, a folder with an index.html, or a ChatCut .jsx file")
    save.add_argument("--about", required=True, help="one line: what it is and when to use it")
    save.add_argument("--file", help="the rendered file or a still, for the bank's picture")
    save.add_argument("--properties", help="for a ChatCut graphic: a JSON file with its properties list")
    save.add_argument("--set", action="append", metavar="name=value", help="a setting it was made with; repeat for each")
    save.add_argument("--replace", action="store_true", help="take the place of a saved graphic with the same name")
    save.add_argument("--workspace", help="the workspace folder (default: the one this skill is in)")

    args = parser.parse_args()
    return {"check": cmd_check, "render": cmd_render, "options": cmd_options,
            "sheet": cmd_sheet, "save": cmd_save}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
