#!/usr/bin/env python3
"""
cover_frame.py: pick a cover image for a video ad, and pull frames to read. Standard library
plus ffmpeg (the free program that reads video). Nothing is uploaded and nothing is charged.

A cover is the still picture Meta shows before a video ad plays. Meta's automatic one is small
and blurry, so the Ad Creator saves a clear frame beside the video and the Ad Launcher uploads it.

Run it from the workspace folder.

Commands
    check       Is ffmpeg on this computer? Changes nothing.

    options     Save 3 clear frames to choose a cover from.
        python3 cover_frame.py options --video "ads/2-creative/<batch>/final/<video file>" \
            --out "ads/2-creative/<batch>/drafts"
        It looks at moments spread through the video, prefers a pause in the talking (so the
        mouth is less likely to be mid-word) and keeps the sharpest. It cannot see whether eyes
        are open: look at each picture before showing it.
        Add --at 7.5 (repeatable, seconds) to take exact moments instead.

    frames      Save small frames through the whole video, two a second, named by their time,
                so the words on screen can be read. The folder has to be new or empty, so one
                video's frames are never mixed with another's. The result says whether every
                moment was saved (whole_video_covered) and lists any gaps.
        python3 cover_frame.py frames --video "<same video>" \
            --out "ads/2-creative/<batch>/evidence/<video file name>/frames"

    set         Make one picture the cover. It is saved beside the video as
                <video name>-cover.jpg, which is where the Ad Launcher looks. Always a real JPG:
                a PNG is converted.
        python3 cover_frame.py set --from "<a picture>" --video "ads/2-creative/<batch>/final/<video file>"

    fingerprint Print the size and a fingerprint (SHA-256) of files, so anyone can tell later
                whether a file is still the one that was approved. Changes nothing.
        python3 cover_frame.py fingerprint --file "<video>" --file "<cover>"

What it will not do
    - Read or write outside the workspace. Every path is checked after links are followed.
    - Write anywhere but a batch folder inside ads/2-creative/.
    - Write through a link. A link sitting where a file would be saved is refused, and so is
      an ads/2-creative folder that is itself a link to somewhere else.
    - Call a picture good without opening it. A cover is decoded whole before it is accepted.
    - Change, move or delete the video, or delete anything in the workspace. A file that is
      already there is never written over: a new file gets a new name, and with --replace an
      old cover is renamed and kept, and only after the new one is known to be good.
    Pictures are first made in the computer's own temporary folder, which this script makes
    and clears itself, and are then saved into the workspace.

Every run ends with one line starting RESULT= followed by JSON.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

VIDEO_EXTS = (".mp4", ".mov", ".m4v", ".mkv", ".webm")
IMAGE_EXTS = (".jpg", ".jpeg", ".png")
TOOLS_BIN = Path.home() / ".noeai-tools" / "venv" / ("Scripts" if os.name == "nt" else "bin")
SMALL_WIDTH = 160  # frames are judged at this width; the saved pictures are full size
JPEG_START = bytes([0xFF, 0xD8, 0xFF])
PNG_START = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])


def finish(result, code=0):
    print("RESULT=" + json.dumps(result))
    sys.exit(code)


def refuse(error, say, **more):
    result = {"ok": False, "error": error, "say": say}
    result.update(more)
    finish(result, 1)


# ---------- where things are ----------

def find_ffmpeg():
    """The private tools folder first (where the other skills install it), then the usual places."""
    local = TOOLS_BIN / ("ffmpeg.exe" if os.name == "nt" else "ffmpeg")
    if local.exists():
        return str(local)
    return shutil.which("ffmpeg")


def looks_like_workspace(folder):
    return (folder / "ads" / "2-creative").is_dir() and (folder / "reference").is_dir()


def find_workspace():
    here = Path.cwd().resolve()
    for folder in [here] + list(here.parents):
        if looks_like_workspace(folder):
            return folder
    try:
        shipped = Path(__file__).resolve().parents[4]
    except IndexError:
        shipped = None
    if shipped and looks_like_workspace(shipped):
        return shipped
    refuse("not_in_workspace",
           "Run this from the workspace folder: the one that holds ads/ and reference/.")


def is_inside(path, folder):
    try:
        path.relative_to(folder)
        return True
    except ValueError:
        return False


def real(path_text):
    """The path with ~ opened and every link followed, so a link cannot lead outside."""
    return Path(os.path.realpath(os.path.expanduser(str(path_text))))


def taken(path):
    """True for a file, a folder or a link, including a link that points at nothing."""
    return os.path.lexists(str(path))


def creative_folder(workspace):
    """The real ads/2-creative folder. Refused if it, or ads/, is a link to somewhere else."""
    ads = workspace / "ads"
    creative = ads / "2-creative"
    if os.path.islink(str(ads)) or os.path.islink(str(creative)) or real(creative) != creative \
            or not creative.is_dir():
        refuse("creative_folder_is_a_link",
               "ads/2-creative in this workspace is a link to another place, not a plain folder, "
               "so I will not save anything through it.")
    return creative


def need_inside_workspace(path_text, workspace, what):
    path = real(path_text)
    if not is_inside(path, workspace):
        refuse("outside_workspace",
               "The %s is outside the workspace, so I left it alone. Copy it into the ad's "
               "batch folder first." % what, path=path_text)
    return path


def need_in_batch(path_text, workspace, what):
    """Inside ads/2-creative/<a batch folder>/, and not the person's own photos."""
    path = need_inside_workspace(path_text, workspace, what)
    creative = creative_folder(workspace)
    if not is_inside(path, creative) or path == creative:
        refuse("outside_ads_creative",
               "The %s has to be inside a batch folder in ads/2-creative/." % what, path=path_text)
    batch = path.relative_to(creative).parts[0]
    if batch.startswith("_") or batch.startswith("."):
        refuse("outside_ads_creative",
               "The %s has to be inside a batch folder in ads/2-creative/, not %s." % (what, batch),
               path=path_text)
    batch_folder = creative / batch
    if os.path.islink(str(batch_folder)) or not batch_folder.is_dir():
        refuse("no_batch_folder",
               "The %s has to be inside a batch folder that already exists in ads/2-creative/. "
               "Make the batch folder first." % what, path=path_text)
    return path


def need_video(path_text, workspace):
    path = need_inside_workspace(path_text, workspace, "video")
    if not path.is_file():
        refuse("file_not_found", "I could not find that video.", path=path_text)
    if path.suffix.lower() not in VIDEO_EXTS:
        refuse("not_a_video_file", "That file is not a video.", path=path_text)
    return path


def need_out_folder(path_text, workspace):
    """The folder to save into: no link, inside a batch. It is made if it is not there."""
    plain = os.path.abspath(os.path.expanduser(path_text))
    if os.path.islink(plain):
        refuse("link_refused", "The folder to save into is a link, so I left it alone.",
               path=path_text)
    out = need_in_batch(path_text, workspace, "folder to save into")
    if taken(out) and not out.is_dir():
        refuse("not_a_folder", "The place to save into is a file, not a folder.", path=path_text)
    return out


def make_folder(out, workspace):
    out.mkdir(parents=True, exist_ok=True)
    if real(out) != out or not is_inside(out, creative_folder(workspace)):
        refuse("outside_ads_creative", "That folder is not a plain folder inside ads/2-creative/.",
               path=str(out))


def free_path(path):
    """A name that is not taken. Nothing already there is ever written over."""
    if not taken(path):
        return path
    for n in range(2, 1000):
        other = path.with_name("%s-%d%s" % (path.stem, n, path.suffix))
        if not taken(other):
            return other
    refuse("too_many_files", "That folder already holds too many files with this name.")


def stage(source, dest, workspace):
    """Write the whole file next to where it will live, under a temporary name, and check it.
    Returns (staged path, '') or (None, the name of the problem). Nothing is at dest yet."""
    if os.path.islink(str(dest)):
        return None, "link_refused"
    parent = dest.parent
    if real(parent) != parent or not is_inside(parent, creative_folder(workspace)):
        return None, "outside_ads_creative"
    staged = parent / (".%s.part-%d" % (dest.name, os.getpid()))
    made = False
    try:
        data = Path(source).read_bytes()
        if not data:
            return None, "not_made"
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
        handle = os.open(str(staged), flags, 0o644)  # fails if anything, even a link, is there
        made = True
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        if staged.stat().st_size != len(data) or not looks_whole_jpeg(staged):
            raise OSError("the file did not arrive whole")
        return staged, ""
    except OSError:
        if made:
            discard(staged)
        return None, "write_failed"


def discard(staged):
    """Remove this script's own temporary file. Never anything else."""
    try:
        if staged and ".part-" in staged.name and staged.name.startswith("."):
            staged.unlink()
    except OSError:
        pass


def commit(staged, dest):
    """Give the finished file its real name. Never over anything: it fails if dest is taken.
    The file is already complete, so a half-written file can never appear at dest."""
    if taken(dest):
        discard(staged)
        return "link_refused" if os.path.islink(str(dest)) else "file_exists"
    try:
        try:
            os.link(str(staged), str(dest))  # all or nothing, and refuses a name that is taken
            discard(staged)
        except (OSError, NotImplementedError, AttributeError):
            if taken(dest):
                raise OSError("taken")
            os.rename(str(staged), str(dest))  # for drives that cannot make a second name
        return ""
    except OSError:
        discard(staged)
        return "file_exists" if taken(dest) else "write_failed"


def install(temp_file, dest, workspace):
    """Save a finished file into the workspace. Never through a link, never over anything.
    Returns '' when it worked, or the name of the problem."""
    if taken(dest):
        return "link_refused" if os.path.islink(str(dest)) else "file_exists"
    staged, problem = stage(temp_file, dest, workspace)
    return problem or commit(staged, dest)


def picture_kind(path):
    """'jpeg', 'png' or '' from the file's first bytes, whatever its name says. A first look
    only: decodes() is what proves a picture is whole."""
    try:
        with open(str(path), "rb") as handle:
            head = handle.read(8)
    except OSError:
        return ""
    if head[:3] == JPEG_START:
        return "jpeg"
    if head == PNG_START:
        return "png"
    return ""


def looks_whole_jpeg(path):
    """Starts and ends the way a JPG does, and is not tiny. Cheap; used on every frame."""
    try:
        size = path.stat().st_size
        with open(str(path), "rb") as handle:
            head = handle.read(3)
            handle.seek(max(0, size - 2))
            tail = handle.read(2)
    except OSError:
        return False
    return size > 200 and head == JPEG_START and tail == bytes([0xFF, 0xD9])


def decodes(path, temp_folder):
    """True only if a program can open and read the whole picture without a complaint."""
    ffmpeg = find_ffmpeg()
    if ffmpeg:
        got = run([ffmpeg, "-hide_banner", "-v", "error", "-xerror", "-i", str(path),
                   "-frames:v", "1", "-f", "null", "-"])
        return got.returncode == 0 and not got.stderr.strip()
    if shutil.which("sips"):  # the picture tool that comes with every Mac
        probe_out = Path(temp_folder) / "decode-check.png"
        if probe_out.exists():
            probe_out.unlink()  # this script's own temporary file
        got = run(["sips", "-s", "format", "png", str(path), "--out", str(probe_out)])
        return got.returncode == 0 and probe_out.is_file() and probe_out.stat().st_size > 0 \
            and not got.stderr.strip()
    return False


def fingerprint(path):
    digest = hashlib.sha256()
    with open(str(path), "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return {"bytes": path.stat().st_size, "sha256": digest.hexdigest()}


# ---------- reading the video ----------

def run(cmd, binary=False):
    return subprocess.run(cmd, capture_output=True, text=not binary)


def find_ffprobe(ffmpeg):
    name = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    beside = Path(ffmpeg).parent / name
    if beside.exists():
        return str(beside)
    return shutil.which("ffprobe")


def probe(ffmpeg, video):
    """(length in seconds, has a picture, where the length came from).
    ffprobe's own structured answer when it is there. Otherwise ffmpeg's report, reading only
    the one line ffmpeg itself prints for the file, never words inside a title or comment."""
    ffprobe = find_ffprobe(ffmpeg)
    if ffprobe:
        got = run([ffprobe, "-v", "error", "-show_entries",
                   "format=duration:stream=codec_type,duration,disposition", "-of", "json",
                   str(video)])
        try:
            data = json.loads(got.stdout) if got.returncode == 0 else {}
        except ValueError:
            data = {}
        lengths, has_picture = [], False
        for stream in data.get("streams") or []:
            if stream.get("codec_type") != "video":
                continue
            if (stream.get("disposition") or {}).get("attached_pic"):
                continue
            has_picture = True
            try:
                lengths.append(float(stream.get("duration")))
            except (TypeError, ValueError):
                pass
        try:
            lengths.append(float((data.get("format") or {}).get("duration")))
        except (TypeError, ValueError):
            pass
        lengths = [x for x in lengths if x > 0]
        if lengths:
            return max(lengths), has_picture, "ffprobe"
    report = run([ffmpeg, "-hide_banner", "-i", str(video)]).stderr
    found = re.findall(r"(?m)^  Duration: (\d+):(\d\d):(\d\d(?:\.\d+)?), start: ", report)
    length = None
    if len(found) == 1:  # more than one such line means it cannot be trusted
        h, m, sec = found[0]
        length = int(h) * 3600 + int(m) * 60 + float(sec)
    has_picture = any(re.match(r"\s+Stream #\S+.*: Video: ", line) and "attached pic" not in line
                      for line in report.splitlines())
    return length, has_picture, "ffmpeg report"


def picture_after(ffmpeg, video, at, temp_folder):
    """True if the video still has a picture at this moment. Used to catch a wrong length."""
    temp = Path(temp_folder) / "after.jpg"
    if temp.exists():
        temp.unlink()  # this script's own temporary file
    got = run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-ss", "%.3f" % at,
               "-i", str(video), "-frames:v", "1", "-q:v", "2", str(temp)])
    return got.returncode == 0 and temp.is_file() and temp.stat().st_size > 0


def pauses(ffmpeg, video):
    """Stretches with no talking, as (start, end) in seconds. Empty when there is no sound."""
    report = run([ffmpeg, "-hide_banner", "-nostats", "-i", str(video), "-vn",
                  "-af", "silencedetect=noise=-32dB:d=0.2", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"silence_start:\s*(-?\d+(?:\.\d+)?)", report)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*(-?\d+(?:\.\d+)?)", report)]
    return [(max(0.0, s), e) for s, e in zip(starts, ends) if e > s]


def small_frame(ffmpeg, video, at):
    """One frame as grey dots, SMALL_WIDTH wide. Returns (bytes, height) or (b'', 0)."""
    out = run([ffmpeg, "-hide_banner", "-loglevel", "error", "-ss", "%.3f" % at, "-i", str(video),
               "-frames:v", "1", "-vf", "scale=%d:-2,format=gray" % SMALL_WIDTH,
               "-f", "rawvideo", "-pix_fmt", "gray", "-"], binary=True).stdout
    height = len(out) // SMALL_WIDTH
    return (out[:height * SMALL_WIDTH], height) if height >= 8 else (b"", 0)


def sharpness(dots, height):
    """How much neighbouring dots differ. A blurred frame scores low, a crisp one high."""
    w, total, count = SMALL_WIDTH, 0, 0
    for y in range(0, height - 1):
        row = y * w
        for x in range(0, w - 1, 2):
            i = row + x
            p = dots[i]
            total += abs(p - dots[i + 1]) + abs(p - dots[i + w])
            count += 1
    return total / count if count else 0.0


def brightness(dots):
    return sum(dots[::7]) / max(1, len(dots[::7]))


def save_frame(ffmpeg, video, at, path, workspace, temp_folder, width=None):
    """One frame as a JPG: made in the temporary folder, checked, then saved into the workspace.
    Returns '' when it worked, or the name of the problem."""
    temp = Path(temp_folder) / "frame.jpg"
    if temp.exists():
        temp.unlink()  # this script's own temporary file
    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-ss", "%.3f" % at, "-i", str(video),
           "-frames:v", "1", "-q:v", "2"]
    if width:
        cmd += ["-vf", "scale=%d:-2" % width]
    got = run(cmd + [str(temp)])
    if got.returncode != 0 or not temp.is_file() or not looks_whole_jpeg(temp):
        return "not_made"
    return install(temp, path, workspace)


def clock(seconds):
    seconds = max(0.0, seconds)
    return "%d:%04.1f" % (int(seconds // 60), seconds % 60)


def start(args):
    """The checks every command that reads a video shares."""
    workspace = find_workspace()
    ffmpeg = find_ffmpeg()
    if not ffmpeg:
        refuse("missing_tools",
               "ffmpeg, the free program that reads video, is not on this computer yet.",
               missing=["ffmpeg"])
    video = need_video(args.video, workspace)
    out = need_out_folder(args.out, workspace)
    length, has_picture, args.length_from = probe(ffmpeg, video)
    if not has_picture or not length or length <= 0:
        refuse("not_a_video_file", "That file has no picture in it, or it could not be read.",
               path=args.video)
    return workspace, ffmpeg, video, out, length


# ---------- commands ----------

def cmd_check(_args):
    ffmpeg = find_ffmpeg()
    finish({"ok": bool(ffmpeg), "ffmpeg": bool(ffmpeg),
            "missing": [] if ffmpeg else ["ffmpeg"]})


def cmd_options(args):
    workspace, ffmpeg, video, out, length = start(args)
    if not 1 <= args.count <= 6:
        refuse("count_must_be_1_to_6", "Ask for between 1 and 6 pictures.")
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", args.name or video.stem).strip("-") or "ad"

    if args.at:
        moments = [{"at": t, "in_pause": None, "sharpness": None}
                   for t in args.at if 0 <= t < length]
        if not moments:
            refuse("time_outside_video", "Those moments are not inside the video, which is "
                   "%s long." % clock(length))
    else:
        # The first and last moments are skipped: they are often a fade, a blink or a half-word.
        lo, hi = length * 0.06, length * 0.94
        quiet = pauses(ffmpeg, video)
        times = [(lo + (hi - lo) * (i + 0.5) / 16, False) for i in range(16)]
        times += [((s + e) / 2, True) for s, e in quiet if lo <= (s + e) / 2 <= hi][:14]
        scored = []
        for at, in_pause in times:
            dots, height = small_frame(ffmpeg, video, at)
            if not dots:
                continue
            light = brightness(dots)
            if light < 18 or light > 240:  # a black or blown-out frame is no cover
                continue
            sharp = sharpness(dots, height)
            scored.append({"at": round(at, 2), "in_pause": in_pause, "sharpness": round(sharp, 2),
                           "score": sharp * (1.12 if in_pause else 1.0)})
        if not scored:
            refuse("no_clear_frame", "I could not find a clear frame in this video.")
        scored.sort(key=lambda m: m["score"], reverse=True)
        gap, moments = max(0.6, length / (args.count * 3.0)), []
        for m in scored:  # the best ones, but not three pictures of the same second
            if all(abs(m["at"] - k["at"]) >= gap for k in moments):
                moments.append(m)
            if len(moments) == args.count:
                break
        moments.sort(key=lambda m: m["at"])

    make_folder(out, workspace)
    saved, problems = [], []
    with tempfile.TemporaryDirectory(prefix="noeai-cover-") as temp_folder:
        for letter, m in zip("ABCDEF", moments):
            path = free_path(out / ("%s-cover-option-%s.jpg" % (name, letter)))
            problem = save_frame(ffmpeg, video, m["at"], path, workspace, temp_folder)
            if problem:
                problems.append({"at": clock(m["at"]), "problem": problem})
                continue
            saved.append({"option": letter, "file": str(path.relative_to(workspace)),
                          "at_seconds": m["at"], "at": clock(m["at"]),
                          "in_a_pause": m["in_pause"], "sharpness": m["sharpness"]})
    finish({"ok": bool(saved), "video": str(video.relative_to(workspace)), "options": saved,
            "problems": problems, "video_length": clock(length),
            "note": "Look at each picture before showing it: eyes open, mouth closed or "
                    "smiling, nothing cut off, and any words in it pass the rules check. "
                    "This script cannot see faces."},
           0 if saved else 1)


def cmd_frames(args):
    workspace, ffmpeg, video, out, length = start(args)
    if out.is_dir() and any(out.iterdir()):
        refuse("folder_not_empty",
               "That frames folder already has files in it. Each video gets its own new folder, "
               "so one video's frames are never read as another's.", path=args.out)
    every = args.every if args.every else 0.5
    if every < 0.25:
        refuse("every_too_small", "Frames can be at most four a second.")
    if args.most < 1:
        refuse("most_too_small", "Ask for at least one frame.")
    times, n = [], 0
    while n * every < length:
        times.append(round(n * every, 2))
        n += 1
    wanted = len(times)
    cut_short = wanted > args.most
    times = times[:args.most]

    make_folder(out, workspace)
    saved, failed = [], []
    with tempfile.TemporaryDirectory(prefix="noeai-cover-") as temp_folder:
        for attempt in (1, 2):  # a frame that did not save gets one more try
            todo, failed = (times if attempt == 1 else failed), []
            for t in todo:
                path = out / ("frame-%02dm%04.1fs.jpg" % (int(t // 60), t % 60))
                problem = save_frame(ffmpeg, video, t, path, workspace, temp_folder,
                                     width=args.width)
                if problem:
                    failed.append(t)
                else:
                    saved.append({"file": str(path.relative_to(workspace)), "at": clock(t),
                                  "at_seconds": t})
            if not failed:
                break
        # If the video still has a picture well past the length it reported, the length is wrong
        # and frames are missing from the end. Then nothing here may be called complete.
        length_trusted = not picture_after(ffmpeg, video, length + max(1.0, every), temp_folder)
    saved.sort(key=lambda f: f["at_seconds"])
    # Coverage is counted from the frames that were really saved, never from the ones asked for.
    last = saved[-1]["at_seconds"] if saved else None
    whole = (bool(saved) and not failed and not cut_short and length_trusted
             and last + every >= length)
    result = {"ok": bool(saved), "video": str(video.relative_to(workspace)),
              "video_fingerprint": fingerprint(video),
              "folder": str(out.relative_to(workspace)),
              "frames_saved": len(saved), "frames_wanted": wanted,
              "every_seconds": round(every, 2), "video_length": clock(length),
              "length_read_from": args.length_from, "length_trusted": length_trusted,
              "first": saved[0]["file"] if saved else None,
              "last": saved[-1]["file"] if saved else None,
              "covered_to": clock(last) if saved else None,
              "gaps": [{"at": clock(t), "at_seconds": t} for t in sorted(failed)],
              "stopped_early_at_most": cut_short,
              "whole_video_covered": whole}
    if not length_trusted:
        result["say"] = ("The video goes on past the length it reports, so I cannot tell how "
                         "long it is and frames are missing from the end. What is on screen has "
                         "not been fully checked. Do not pass the check on this.")
    elif not whole:
        result["say"] = ("Not every moment of the video was saved as a frame, so what is on "
                         "screen has not been fully checked. Do not pass the check on this.")
    finish(result, 0 if saved else 1)


def cmd_set(args):
    workspace = find_workspace()
    video = need_in_batch(args.video, workspace, "video")
    if not video.is_file():
        refuse("file_not_found", "I could not find that video.", path=args.video)
    if video.suffix.lower() not in VIDEO_EXTS:
        refuse("not_a_video_file", "That file is not a video.", path=args.video)
    picture = need_inside_workspace(args.source, workspace, "picture")
    if not picture.is_file():
        refuse("file_not_found", "I could not find that picture.", path=args.source)
    if picture.suffix.lower() not in IMAGE_EXTS:
        refuse("not_a_picture", "The cover has to be a JPG or PNG picture.", path=args.source)
    kind = picture_kind(picture)  # what the file really is, whatever its name says
    if not kind:
        refuse("not_a_picture", "That file is not a real JPG or PNG picture.", path=args.source)

    cover = video.with_name(video.stem + "-cover.jpg")
    if os.path.islink(str(cover)):
        refuse("link_refused", "A link is sitting where the cover goes, so I left it alone.",
               cover=str(cover.relative_to(workspace)))
    same_file = taken(cover) and picture == cover
    if taken(cover) and not cover.is_file():
        refuse("cover_exists", "Something that is not a picture is where the cover goes.",
               cover=str(cover.relative_to(workspace)))

    kept = None
    with tempfile.TemporaryDirectory(prefix="noeai-cover-") as temp_folder:
        # 0. Open the picture and read all of it. A cut-off or broken file stops here.
        if not decodes(picture, temp_folder):
            if not find_ffmpeg() and not shutil.which("sips"):
                refuse("missing_tools", "Nothing on this computer can open that picture to "
                       "check it. Nothing was changed.", missing=["ffmpeg"])
            refuse("not_a_picture", "That picture is broken or cut off, so I did not use it. "
                   "Nothing was changed.", path=args.source)
        if same_file and kind == "jpeg":
            finish({"ok": True, "cover": str(cover.relative_to(workspace)), "unchanged": True,
                    "cover_fingerprint": fingerprint(cover)})
        if taken(cover) and not same_file and not args.replace:
            refuse("cover_exists", "This video already has a cover. Say so if you want it "
                   "replaced; the old one is kept under another name.",
                   cover=str(cover.relative_to(workspace)))

        # 1. Make the new cover somewhere else as a real JPG, and read all of it back.
        temp = Path(temp_folder) / "cover.jpg"
        if kind == "jpeg":
            shutil.copyfile(str(picture), str(temp))
        else:
            ffmpeg = find_ffmpeg()
            if ffmpeg:
                run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(picture),
                     "-frames:v", "1", "-q:v", "2", str(temp)])
            else:
                run(["sips", "-s", "format", "jpeg", str(picture), "--out", str(temp)])
        if not temp.is_file() or not looks_whole_jpeg(temp) or not decodes(temp, temp_folder):
            refuse("cover_not_saved", "The new cover could not be made, so nothing was changed.")

        # 2. Write it, whole, beside where it will live. The old cover has still not moved.
        staged, problem = stage(temp, cover, workspace)
        if problem:
            refuse("cover_not_saved", "The new cover could not be written (%s), so nothing was "
                   "changed." % problem)

        # 3. Move the old one aside (kept, never deleted), then give the new one its name.
        #    If anything fails here the old one goes straight back.
        try:
            if taken(cover):
                kept = free_path(cover.with_name("%s-old-%s.jpg" % (
                    cover.stem, datetime.now().strftime("%H%M%S"))))
                cover.rename(kept)
            problem = commit(staged, cover)
        except OSError:
            problem = "write_failed"
            discard(staged)
        if problem:
            if kept and not taken(cover):
                kept.rename(cover)
            refuse("cover_not_saved", "The cover could not be saved (%s). The old one is "
                   "where it was." % problem)
    finish({"ok": True, "cover": str(cover.relative_to(workspace)),
            "video": str(video.relative_to(workspace)),
            "cover_fingerprint": fingerprint(cover), "video_fingerprint": fingerprint(video),
            "old_cover_kept_as": str(kept.relative_to(workspace)) if kept else None,
            "note": "A new or changed cover has not been checked or approved yet."})


def cmd_fingerprint(args):
    workspace = find_workspace()
    files = []
    for text in args.file:
        path = need_inside_workspace(text, workspace, "file")
        if not path.is_file():
            refuse("file_not_found", "I could not find that file.", path=text)
        entry = {"file": str(path.relative_to(workspace))}
        entry.update(fingerprint(path))
        files.append(entry)
    finish({"ok": True, "files": files})


def main():
    ap = argparse.ArgumentParser(description="Cover image and frames for a video ad")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("check")

    op = sub.add_parser("options")
    op.add_argument("--video", required=True)
    op.add_argument("--out", required=True, help="the batch's drafts folder")
    op.add_argument("--count", type=int, default=3)
    op.add_argument("--name", help="the ad's short name (default: the video's file name)")
    op.add_argument("--at", type=float, action="append",
                    help="an exact moment in seconds. Repeatable. Skips the automatic choice")

    fr = sub.add_parser("frames")
    fr.add_argument("--video", required=True)
    fr.add_argument("--out", required=True, help="a new, empty frames folder for this one video")
    fr.add_argument("--every", type=float, help="seconds between frames (default: 0.5)")
    fr.add_argument("--most", type=int, default=600, help="the most frames to save")
    fr.add_argument("--width", type=int, default=540, help="width of each saved frame")

    st = sub.add_parser("set")
    st.add_argument("--from", dest="source", required=True, help="the picture to use as the cover")
    st.add_argument("--video", required=True, help="the ad's video, in the batch's final folder")
    st.add_argument("--replace", action="store_true",
                    help="replace a cover that is already there. The old one is renamed and kept")

    fp = sub.add_parser("fingerprint")
    fp.add_argument("--file", action="append", required=True,
                    help="a file in the workspace. Repeatable")

    args = ap.parse_args()
    {"check": cmd_check, "options": cmd_options, "frames": cmd_frames, "set": cmd_set,
     "fingerprint": cmd_fingerprint}[args.command](args)


if __name__ == "__main__":
    main()
