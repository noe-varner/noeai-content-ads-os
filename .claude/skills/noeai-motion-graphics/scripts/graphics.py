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

The first render downloads the HyperFrames tool (about 110 MB) through npx,
so the person must have said yes to that before you run it.
"""

import argparse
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
    if all_ok:
        print("RESULT: ready. All three are here.")
    else:
        print("RESULT: not ready. Use ChatCut's built-in graphics instead, or install what is missing.")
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


def cmd_render(args):
    starter = os.path.normpath(os.path.join(STARTERS_DIR, args.starter))
    if not os.path.isfile(os.path.join(starter, "index.html")):
        names = sorted(d for d in os.listdir(STARTERS_DIR) if os.path.isdir(os.path.join(STARTERS_DIR, d)))
        print("No starter called '%s'. The starters are: %s" % (args.starter, ", ".join(names)))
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
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "%s.%s" % (args.name or args.starter, args.format))

    work = tempfile.mkdtemp(prefix="noeai-graphic-")
    try:
        project = os.path.join(work, args.starter)
        shutil.copytree(starter, project)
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

        cmd = [
            "npx", "--yes", HYPERFRAMES, "render", project,
            "--format", args.format,
            "--variables", json.dumps(values),
            "--strict-variables",
            "--output", out_file,
        ]
        run = subprocess.run(cmd, env=env, cwd=project, capture_output=True, text=True)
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
    render.add_argument("starter", help="pop-card, counter or list-item")
    render.add_argument("--out", required=True, help="the folder to save into (the video's graphics folder)")
    render.add_argument("--name", help="file name without its ending (default: the starter's name)")
    render.add_argument("--set", action="append", metavar="name=value", help="one setting; repeat for each")
    render.add_argument("--seconds", type=float, help="how long the graphic lasts (1.5 to 10)")
    render.add_argument("--format", choices=["webm", "mov"], default="webm", help="webm (small, default) or mov (large)")
    args = parser.parse_args()
    return cmd_check(args) if args.command == "check" else cmd_render(args)


if __name__ == "__main__":
    sys.exit(main())
