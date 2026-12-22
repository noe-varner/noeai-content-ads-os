#!/usr/bin/env python3
"""
Helpers for cutting short clips out of a long recording, on this computer.

  python3 clip.py check
      Says what is installed and what is missing. Changes nothing.

  python3 clip.py install-ffmpeg
      Puts ffmpeg (the free program that cuts video) in the private tools
      folder the noeai-transcribe skill made. Only run after the person says yes.

  python3 clip.py info "<link>"
      Title, channel, length and rough size of a video link. Downloads nothing.

  python3 clip.py fetch "<link>" --out-dir content/longform/<folder>/source
      Downloads the person's own video so it can be cut.

  python3 clip.py transcript "<file>" --out-dir content/longform/<folder>/transcript
      Writes transcript.txt (one line per phrase, each with its time) and
      transcript.json (every word with its time).

  python3 clip.py words transcript.json --from 12:30 --to 13:15
      Prints each word in that stretch with its exact time, to set cut points.

  python3 clip.py find transcript.json "the exact phrase"
      Where a phrase is said.

  python3 clip.py frames "<file>" --at 12:40,31:05 --out-dir <folder>
      One still picture per time, to see who and what is on screen.

  python3 clip.py cut "<file>" --ranges 12:31.2-13:04.8 --out <folder>/clips/rough/q4-name.mp4
      Cuts the range (or several ranges, joined in the order given) into a new
      file. The recording itself is never changed. Add --wide for a longer video:
      the picture is fitted into a 16:9 frame (bars are added, nothing is cropped).

  python3 clip.py pending --longform content/longform
      Recordings already in the workspace that have not been clipped yet.

  python3 clip.py review-page --clips <folder>/clips/review/clips.json --out <folder>/clips/review/page ...
      Builds the Approve / Deny review page for the rough cuts. It runs the
      Editor skill's review_page.py in its many-clips mode; same options.

Every command ends with one line of JSON, so the agent can read the result.
Standard library only. It borrows the tools folder and the tool checks from the
noeai-transcribe skill, which must sit next to this skill.
"""

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TRANSCRIBE_PY = os.path.normpath(os.path.join(
    HERE, "..", "..", "noeai-transcribe", "scripts", "transcribe.py"))

REVIEW_PAGE_PY = os.path.normpath(os.path.join(
    HERE, "..", "..", "noeai-shortform-editor", "scripts", "review_page.py"))

AUDIO_EXTS = (".mp3", ".m4a", ".wav", ".aac", ".ogg", ".opus", ".flac", ".aiff", ".aif")

# Said word for word when a Fathom share link cannot be read or downloaded.
FATHOM_SAY = ("I could not download that Fathom link. In Fathom, open the call, choose Download, "
              "and drop the file here.")


def is_fathom(url):
    return bool(re.search(r"https?://([\w-]+\.)*fathom\.video/", url or "", re.I))


def finish(payload, code=0):
    """Print the one-line JSON result and stop."""
    print(json.dumps(payload, ensure_ascii=False))
    sys.exit(code)


def load_transcribe():
    """The noeai-transcribe script, used as a library, so nothing is built twice."""
    if not os.path.isfile(TRANSCRIBE_PY):
        finish({"ok": False, "error": "transcribe_skill_missing", "detail": TRANSCRIBE_PY,
                "say": "The noeai-transcribe skill is not in this workspace, and clipping needs it."}, 1)
    spec = importlib.util.spec_from_file_location("noeai_transcribe", TRANSCRIBE_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


T = load_transcribe()


def hop_to_tools_python():
    """If the private tools folder exists, carry on inside it, with its programs on the path."""
    if os.path.isdir(T.VENV_BIN):
        os.environ["PATH"] = T.VENV_BIN + os.pathsep + os.environ.get("PATH", "")
    if T.in_tools_python() or not os.path.exists(T.VENV_PYTHON):
        return
    result = subprocess.run([T.VENV_PYTHON, os.path.abspath(__file__)] + sys.argv[1:])
    sys.exit(result.returncode)


def run_quiet(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def need_ffmpeg():
    ffmpeg = T.find_program("ffmpeg")
    if not ffmpeg:
        finish({"ok": False, "error": "missing_tools", "missing": ["ffmpeg"],
                "say": "The program that cuts video is not installed."}, 1)
    return ffmpeg


# ---------------------------------------------------------------- times

def parse_time(text):
    """'754.2', '12:34.2' or '1:02:03.5' to seconds."""
    text = str(text).strip()
    if not re.fullmatch(r"\d+(:\d{1,2}){0,2}(\.\d+)?", text):
        raise ValueError("not a time: %r" % text)
    seconds = 0.0
    for part in text.split(":"):
        seconds = seconds * 60 + float(part)
    return seconds


def clock(seconds, tenths=False):
    seconds = max(0.0, float(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if tenths:
        return "%d:%02d:%04.1f" % (hours, minutes, secs) if hours else "%d:%04.1f" % (minutes, secs)
    return "%02d:%02d:%02d" % (hours, minutes, int(secs))


def parse_ranges(text):
    ranges = []
    for piece in text.split(","):
        piece = piece.strip()
        if not piece:
            continue
        if piece.count("-") != 1:
            raise ValueError("a range is start-end, for example 12:31-13:05: %r" % piece)
        start, end = (parse_time(part) for part in piece.split("-"))
        if end <= start:
            raise ValueError("the end is not after the start: %r" % piece)
        ranges.append((start, end))
    if not ranges:
        raise ValueError("no ranges given")
    return ranges


# ---------------------------------------------------------------- reading a file

def existing_media(path):
    path = os.path.abspath(os.path.expanduser(path))
    if not os.path.isfile(path):
        finish({"ok": False, "error": "file_not_found", "detail": path,
                "say": "That file was not found."}, 1)
    if not path.lower().endswith(T.MEDIA_EXTS):
        finish({"ok": False, "error": "not_a_video_or_audio_file", "detail": path,
                "say": "That file is not a video or audio file."}, 1)
    return path


def probe(ffmpeg, path):
    """Length, and whether it has picture and sound, read from ffmpeg's own report.
    "size" is the picture as it is shown: a phone recording stored on its side is given turned upright,
    and pixels that are not square are counted at the width they are shown at."""
    report = run_quiet([ffmpeg, "-hide_banner", "-i", path]).stderr
    duration = None
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", report)
    if match:
        duration = int(match.group(1)) * 3600 + int(match.group(2)) * 60 + float(match.group(3))
    has_video, size, in_first, turned = False, None, False, False
    for line in report.splitlines():
        if "Stream #" in line:
            in_first = False
        if "Video:" in line and "attached pic" not in line:
            has_video = True
            found = re.search(r"(\d{2,5})x(\d{2,5})", line)
            if found and not size:
                size = [int(found.group(1)), int(found.group(2))]
                in_first = True
                shape = re.search(r"\bSAR (\d+):(\d+)", line)
                if shape and int(shape.group(1)) > 0 and int(shape.group(2)) > 0:
                    size[0] = int(round(size[0] * int(shape.group(1)) / float(int(shape.group(2)))))
        elif in_first:
            # how far the picture is turned when played: "rotation of -90.00 degrees", or "rotate : 90" in older reports
            turn = re.search(r"rotation of (-?\d+(?:\.\d+)?) degrees", line) or re.search(r"^\s*rotate\s*:\s*(-?\d+)", line)
            if turn and int(round(abs(float(turn.group(1))))) % 180 == 90:
                turned = True
    if size and turned:
        size = [size[1], size[0]]
    if path.lower().endswith(AUDIO_EXTS):
        has_video = False
    return {"duration": duration, "has_video": has_video,
            "has_audio": "Audio:" in report, "size": size}


def unique_file(path):
    base, ext = os.path.splitext(path)
    count, candidate = 2, path
    while os.path.exists(candidate):
        candidate = "%s-%d%s" % (base, count, ext)
        count += 1
    return candidate


# ---------------------------------------------------------------- check / install

def cmd_check(_args):
    hop_to_tools_python()
    state = T.status()
    missing = list(state["missing"])
    if not state["ffmpeg"]:
        missing.append("ffmpeg")
    finish({"ok": True, "ffmpeg": state["ffmpeg"], "whisper": state["whisper"],
            "yt_dlp": state["yt_dlp"], "tools_folder_exists": state["tools_folder_exists"],
            "missing": missing,
            "can_cut": state["ffmpeg"],
            "can_transcribe_files": state["can_transcribe_files"],
            "can_read_links": state["can_read_links"]})


def cmd_install_ffmpeg(_args):
    if T.find_program("ffmpeg"):
        finish({"ok": True, "installed": [], "note": "ffmpeg is already on this computer."})
    if not os.path.exists(T.VENV_PYTHON):
        finish({"ok": False, "error": "no_tools_folder",
                "say": "The tools folder does not exist yet. Run the noeai-transcribe install first."}, 1)
    if not T.pip_install(["imageio-ffmpeg"]):
        finish({"ok": False, "error": "install_failed",
                "say": "ffmpeg could not be installed."}, 1)
    found = run_quiet([T.VENV_PYTHON, "-c",
                       "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"])
    binary = found.stdout.strip().splitlines()[-1] if found.stdout.strip() else ""
    if found.returncode != 0 or not os.path.isfile(binary):
        finish({"ok": False, "error": "install_failed",
                "say": "ffmpeg was downloaded but could not be found."}, 1)
    link = os.path.join(T.VENV_BIN, "ffmpeg" + (".exe" if T.IS_WINDOWS else ""))
    try:
        if os.path.lexists(link):
            os.remove(link)
        os.symlink(binary, link)
    except OSError:
        shutil.copy2(binary, link)
    finish({"ok": True, "installed": ["ffmpeg"], "tools_folder": T.TOOLS_DIR})


# ---------------------------------------------------------------- links

def need_ytdlp():
    ytdlp = T.ytdlp_command()
    if not ytdlp:
        finish({"ok": False, "error": "missing_tools", "missing": ["yt-dlp"],
                "say": "The tool that reads video links is not installed."}, 1)
    return ytdlp


def read_link(ytdlp, url):
    info, err = T.video_info(ytdlp, url)
    if info is None:
        finish({"ok": False,
                "error": "needs_login" if T.login_hint(err) else "link_not_readable",
                "detail": (err or "").strip()[-400:], "fathom": is_fathom(url),
                "say": FATHOM_SAY if is_fathom(url) else "This link could not be read from this computer."}, 1)
    return info


def link_summary(info):
    size = info.get("filesize") or info.get("filesize_approx")
    return {"title": info.get("title"),
            "channel": info.get("channel") or info.get("uploader"),
            "channel_handle": info.get("uploader_id") or info.get("channel_id"),
            "channel_link": info.get("channel_url") or info.get("uploader_url"),
            "minutes": round((info.get("duration") or 0) / 60.0, 1) or None,
            "rough_size_mb": round(size / 1e6) if size else None,
            "link": info.get("webpage_url")}


def cmd_info(args):
    hop_to_tools_python()
    payload = link_summary(read_link(need_ytdlp(), args.link.strip()))
    payload["ok"] = True
    finish(payload)


def cmd_fetch(args):
    hop_to_tools_python()
    ytdlp = need_ytdlp()
    url = args.link.strip()
    info = read_link(ytdlp, url)
    os.makedirs(args.out_dir, exist_ok=True)
    slug = T.slugify(args.name or info.get("title") or "recording", "recording")
    ffmpeg = T.find_program("ffmpeg")
    cmd = ytdlp + ["--no-playlist", "--no-warnings", "--no-overwrites",
                   "-o", os.path.join(args.out_dir, slug + ".%(ext)s")]
    if ffmpeg:
        cmd += ["--ffmpeg-location", os.path.dirname(ffmpeg),
                "-f", "bv*[height<=1080]+ba/b[height<=1080]/b", "--merge-output-format", "mp4"]
    else:
        cmd += ["-f", "b[height<=1080]/b"]
    result = run_quiet(cmd + [url])
    if result.returncode != 0:
        finish({"ok": False,
                "error": "needs_login" if T.login_hint(result.stderr) else "download_failed",
                "detail": (result.stderr or "").strip()[-400:], "fathom": is_fathom(url),
                "say": FATHOM_SAY if is_fathom(url)
                else "The video could not be downloaded to this computer."}, 1)
    for name in sorted(os.listdir(args.out_dir)):
        if name.startswith(slug + ".") and not name.endswith((".part", ".ytdl")):
            payload = link_summary(info)
            payload.update({"ok": True, "file": os.path.join(args.out_dir, name)})
            finish(payload)
    finish({"ok": False, "error": "download_failed", "fathom": is_fathom(url),
            "say": FATHOM_SAY if is_fathom(url) else "The download finished but no file was found."}, 1)


# ---------------------------------------------------------------- recordings already here

def cmd_pending(args):
    """Recordings in content/longform/ that have no candidates.md yet, newest first."""
    root = os.path.abspath(os.path.expanduser(args.longform))
    if not os.path.isdir(root):
        finish({"ok": True, "not_clipped": [], "clipped": [], "note": "There is no long-form folder yet."})
    not_clipped, clipped = [], []
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name.startswith("."):
            continue
        if os.path.isfile(path):
            if name.lower().endswith(T.MEDIA_EXTS):      # a recording dropped straight into the folder
                not_clipped.append({"name": os.path.splitext(name)[0], "date": file_day(path),
                                    "date_from": "the day the file was saved", "file": path, "folder": None})
            continue
        source = os.path.join(path, "source")
        files = []
        if os.path.isdir(source):
            files = sorted(os.path.join(source, f) for f in os.listdir(source)
                           if f.lower().endswith(T.MEDIA_EXTS) and not f.startswith("."))
        named = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)", name)
        entry = {"name": (named.group(2) if named else name).replace("-", " "),
                 "date": named.group(1) if named else (file_day(files[0]) if files else None),
                 "date_from": "the folder's name" if named else "the day the file was saved",
                 "file": files[0] if files else None, "folder": path}
        if os.path.isfile(os.path.join(path, "candidates.md")):
            clipped.append(entry)
        elif files:
            not_clipped.append(entry)
    not_clipped.sort(key=lambda e: e["date"] or "", reverse=True)
    finish({"ok": True, "not_clipped": not_clipped, "clipped": clipped})


def file_day(path):
    import datetime
    try:
        return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()
    except OSError:
        return None


# ---------------------------------------------------------------- the review page

def cmd_review_page(args):
    """Run the Editor skill's review_page.py in its many-clips mode, with the tools folder on the path."""
    hop_to_tools_python()
    if not os.path.isfile(REVIEW_PAGE_PY):
        finish({"ok": False, "error": "editor_skill_missing", "detail": REVIEW_PAGE_PY,
                "say": "The review page is built by the Editor skill, and it is not in this workspace."}, 1)
    result = run_quiet([sys.executable, REVIEW_PAGE_PY] + args.rest)
    lines = (result.stdout or "").strip().splitlines()
    if result.returncode != 0 or not lines:
        why = (result.stderr or result.stdout or "").strip()[-500:]
        finish({"ok": False, "error": "review_page_failed", "detail": why,
                "say": "The review page could not be built."}, 1)
    try:
        payload = json.loads(lines[-1])
    except ValueError:
        finish({"ok": False, "error": "review_page_failed", "detail": lines[-1][-400:],
                "say": "The review page could not be built."}, 1)
    payload["ok"] = True
    finish(payload)


# ---------------------------------------------------------------- transcript with times

def timed_segments(path, engine, model, language):
    """A list of {start, end, text, words:[{w, s, e}]} from the Whisper program that is installed."""
    model = model or T.DEFAULT_MODELS[engine]
    out = []
    if engine == "faster-whisper":
        from faster_whisper import WhisperModel
        try:
            whisper_model = WhisperModel(model, device="auto", compute_type="int8")
        except Exception:
            whisper_model = WhisperModel(model, device="cpu", compute_type="int8")
        segments, _info = whisper_model.transcribe(path, language=language, vad_filter=True,
                                                   word_timestamps=True)
        for seg in segments:
            words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)}
                     for w in (seg.words or [])]
            out.append({"start": round(seg.start, 2), "end": round(seg.end, 2),
                        "text": seg.text.strip(), "words": words})
        return out
    if engine == "mlx-whisper":
        import mlx_whisper
        result = mlx_whisper.transcribe(path, path_or_hf_repo=model, language=language,
                                        word_timestamps=True)
    else:
        import whisper
        result = whisper.load_model(model).transcribe(path, language=language,
                                                      word_timestamps=True)
    for seg in result.get("segments") or []:
        words = [{"w": (w.get("word") or "").strip(), "s": round(float(w["start"]), 2),
                  "e": round(float(w["end"]), 2)}
                 for w in (seg.get("words") or []) if "start" in w and "end" in w]
        out.append({"start": round(float(seg["start"]), 2), "end": round(float(seg["end"]), 2),
                    "text": (seg.get("text") or "").strip(), "words": words})
    return out


def drop_repeated_tail(segments):
    """Whisper sometimes repeats one made-up line after the talking stops. Drop the repeats."""
    segments = [seg for seg in segments if seg["text"]]
    while len(segments) >= 3 and segments[-1]["text"] == segments[-2]["text"] == segments[-3]["text"]:
        segments.pop()
    if len(segments) >= 2 and segments[-1]["text"] == segments[-2]["text"]:
        segments.pop()
    return segments


def cmd_transcript(args):
    hop_to_tools_python()
    media = existing_media(args.file)
    engine = T.status()["whisper"]
    if not engine:
        finish({"ok": False, "error": "missing_tools", "missing": ["whisper"],
                "say": "The transcription tool is not installed."}, 1)
    try:
        segments = drop_repeated_tail(timed_segments(media, engine, args.model, args.language))
    except Exception as error:  # the model download or the audio decode can fail
        finish({"ok": False, "error": "transcription_failed", "detail": str(error)[-400:],
                "say": "The transcription did not finish."}, 1)
    word_count = sum(len(seg["text"].split()) for seg in segments)
    if word_count < 3:
        finish({"ok": False, "error": "no_speech_found",
                "say": "No speech was found in this recording."}, 1)
    os.makedirs(args.out_dir, exist_ok=True)
    json_path = unique_file(os.path.join(args.out_dir, "transcript.json"))
    txt_path = os.path.splitext(json_path)[0] + ".txt"
    with open(json_path, "w", encoding="utf-8") as handle:
        json.dump({"source": os.path.basename(media), "made_with": engine,
                   "speaker_names": False, "segments": segments}, handle, ensure_ascii=False)
    with open(txt_path, "w", encoding="utf-8") as handle:
        handle.write("Source: %s\nTranscribed on this computer with %s. Times are "
                     "hours:minutes:seconds from the start of the recording. This transcript "
                     "does not say who is speaking.\n\n" % (os.path.basename(media), engine))
        for seg in segments:
            handle.write("[%s] %s\n" % (clock(seg["start"]), seg["text"]))
    finish({"ok": True, "text_file": txt_path, "word_times_file": json_path, "method": engine,
            "words": word_count, "minutes": round(segments[-1]["end"] / 60.0, 1),
            "has_word_times": any(seg["words"] for seg in segments)})


def load_words(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        finish({"ok": False, "error": "transcript_not_readable", "detail": path,
                "say": "That transcript file could not be read."}, 1)
    words = []
    for seg in data.get("segments") or []:
        if seg.get("words"):
            words.extend(seg["words"])
        else:  # no word times: fall back to the phrase's own start and end
            words.append({"w": seg.get("text", ""), "s": seg.get("start", 0), "e": seg.get("end", 0)})
    return words


def cmd_words(args):
    words = load_words(args.transcript)
    try:
        start, end = parse_time(args.start), parse_time(args.end)
    except ValueError as error:
        finish({"ok": False, "error": "bad_time", "detail": str(error)}, 1)
    picked = [w for w in words if w["e"] >= start and w["s"] <= end]
    finish({"ok": True, "count": len(picked),
            "words": [[w["w"], clock(w["s"], True), clock(w["e"], True)] for w in picked[:1500]]})


def cmd_find(args):
    words = load_words(args.transcript)
    def plain(text):
        return re.sub(r"[^\w']+", "", text.lower())
    wanted = [plain(part) for part in args.phrase.split() if plain(part)]
    said = [plain(w["w"]) for w in words]
    hits = []
    for i in range(len(said) - len(wanted) + 1):
        if wanted and said[i:i + len(wanted)] == wanted:
            hits.append({"start": clock(words[i]["s"], True),
                         "end": clock(words[i + len(wanted) - 1]["e"], True)})
    finish({"ok": True, "count": len(hits), "hits": hits[:50],
            "note": "" if hits else "Not found word for word. The transcript may have misheard "
                                    "it: read the words around the time you expect instead."})


# ---------------------------------------------------------------- frames and cuts

def cmd_frames(args):
    hop_to_tools_python()
    ffmpeg = need_ffmpeg()
    media = existing_media(args.file)
    if not probe(ffmpeg, media)["has_video"]:
        finish({"ok": False, "error": "no_picture",
                "say": "This recording has sound only, so there is nothing to look at."}, 1)
    try:
        times = [parse_time(part) for part in args.at.split(",") if part.strip()]
    except ValueError as error:
        finish({"ok": False, "error": "bad_time", "detail": str(error)}, 1)
    os.makedirs(args.out_dir, exist_ok=True)
    files = []
    for seconds in times[:40]:
        name = "frame-%s.jpg" % clock(seconds).replace(":", "-")
        out = os.path.join(args.out_dir, name)
        result = run_quiet([ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
                            "-ss", "%.3f" % seconds, "-i", media, "-frames:v", "1",
                            "-vf", "scale=960:-2", "-q:v", "4", out])
        if result.returncode == 0 and os.path.isfile(out):
            files.append({"time": clock(seconds), "file": out})
    finish({"ok": bool(files), "frames": files}, 0 if files else 1)


def cmd_cut(args):
    hop_to_tools_python()
    ffmpeg = need_ffmpeg()
    media = existing_media(args.file)
    try:
        ranges = parse_ranges(args.ranges)
    except ValueError as error:
        finish({"ok": False, "error": "bad_range", "detail": str(error),
                "say": "The start and end times could not be read."}, 1)
    facts = probe(ffmpeg, media)
    if not facts["has_audio"] and not facts["has_video"]:
        finish({"ok": False, "error": "not_a_video_or_audio_file", "detail": media,
                "say": "That file has no picture or sound that can be read."}, 1)
    length = facts["duration"]
    padded = []
    for start, end in ranges:
        if length and start >= length:
            finish({"ok": False, "error": "range_past_the_end",
                    "detail": "the recording is %s long" % clock(length),
                    "say": "One of the times is after the end of the recording."}, 1)
        start = max(0.0, start - args.pad_before)
        end = end + args.pad_after
        if length:
            end = min(end, length)
        padded.append((start, end))

    out = os.path.abspath(os.path.expanduser(args.out))
    wanted_ext = ".mp4" if facts["has_video"] else ".m4a"
    out = os.path.splitext(out)[0] + wanted_ext
    if os.path.realpath(out) == os.path.realpath(media):
        finish({"ok": False, "error": "would_overwrite_the_recording",
                "say": "The clip cannot be saved over the recording itself."}, 1)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    out = unique_file(out)

    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-n"]
    for start, end in padded:  # one seek per range, so a late range does not decode the whole file
        cmd += ["-ss", "%.3f" % start, "-t", "%.3f" % (end - start), "-i", media]
    count = len(padded)
    pads = ""
    for i in range(count):
        if facts["has_video"]:
            pads += "[%d:v:0]" % i
        if facts["has_audio"]:
            pads += "[%d:a:0]" % i
    graph = "%sconcat=n=%d:v=%d:a=%d" % (pads, count, int(facts["has_video"]), int(facts["has_audio"]))
    graph += "[vjoin]" if facts["has_video"] else ""
    graph += "[a]" if facts["has_audio"] else ""
    wide_frame = None
    if facts["has_video"]:
        scale = "scale=-2:720" if args.preview else "scale=trunc(iw/2)*2:trunc(ih/2)*2"
        if args.wide and facts["size"]:
            # A longer video is 16:9. Fit the picture inside a 16:9 frame and fill the rest with black:
            # nothing is cropped, because a call's shared screen often has what matters at its edges.
            # facts["size"] is the picture as shown, which is also what the filters below are handed:
            # ffmpeg turns a sideways phone recording upright before them.
            width, height = facts["size"]
            if abs(width / float(height) - 16 / 9.0) > 0.01:
                frame_w = int(max(width, height * 16 / 9.0) / 2 + 0.5) * 2
                frame_h = int(frame_w * 9 / 16.0 / 2 + 0.5) * 2
                frame_w, frame_h = max(frame_w, width + width % 2), max(frame_h, height + height % 2)
                scale = "scale=%d:%d,setsar=1,pad=%d:%d:(ow-iw)/2:(oh-ih)/2:black" % (
                    width + width % 2, height + height % 2, frame_w, frame_h)
                if args.preview:
                    scale += ",scale=-2:720"
                wide_frame = [frame_w, frame_h]
        graph += ";[vjoin]%s,format=yuv420p[v]" % scale
        cmd += ["-filter_complex", graph, "-map", "[v]", "-c:v", "libx264",
                "-preset", "veryfast", "-crf", "28" if args.preview else "18"]
    else:
        cmd += ["-filter_complex", graph]
    if facts["has_audio"]:
        cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "128k" if args.preview else "192k"]
    cmd += ["-movflags", "+faststart", out]

    result = run_quiet(cmd)
    if result.returncode != 0 or not os.path.isfile(out) or os.path.getsize(out) < 1000:
        if os.path.isfile(out):
            os.remove(out)
        finish({"ok": False, "error": "cut_failed", "detail": (result.stderr or "").strip()[-400:],
                "say": "The clip could not be cut."}, 1)
    made = probe(ffmpeg, out)
    if args.wide and facts["has_video"] and not (made["size"] and abs(made["size"][0] / float(made["size"][1]) - 16 / 9.0) <= 0.02):
        os.remove(out)
        finish({"ok": False, "error": "not_wide", "detail": "the cut came out %s" % (made["size"] or "with no readable picture size"),
                "say": "The cut did not come out wide (16:9), so I removed it rather than hand you the wrong shape."}, 1)
    finish({"ok": True, "file": out, "seconds": round(made["duration"] or 0, 1),
            "size_mb": round(os.path.getsize(out) / 1e6, 1),
            "ranges_cut": ["%s-%s" % (clock(s, True), clock(e, True)) for s, e in padded],
            "preview": bool(args.preview), "has_picture": facts["has_video"],
            "picture_size": None if args.preview else (wide_frame or facts["size"]),
            "wide": bool(args.wide), "bars_added": bool(wide_frame)})


def main():
    parser = argparse.ArgumentParser(description="Cut short clips out of a long recording.")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("check", help="say what is installed; changes nothing").set_defaults(run=cmd_check)
    commands.add_parser("install-ffmpeg",
                        help="put ffmpeg in the private tools folder").set_defaults(run=cmd_install_ffmpeg)

    info = commands.add_parser("info", help="what a video link is; downloads nothing")
    info.add_argument("link")
    info.set_defaults(run=cmd_info)

    fetch = commands.add_parser("fetch", help="download the person's own video")
    fetch.add_argument("link")
    fetch.add_argument("--out-dir", required=True)
    fetch.add_argument("--name", help="name for the file, without an ending (default: the video's title)")
    fetch.set_defaults(run=cmd_fetch)

    transcript = commands.add_parser("transcript", help="a transcript with times")
    transcript.add_argument("file")
    transcript.add_argument("--out-dir", required=True)
    transcript.add_argument("--language", help="two-letter language code such as en or es (default: detect it)")
    transcript.add_argument("--model", help="a different Whisper model (default depends on the program)")
    transcript.set_defaults(run=cmd_transcript)

    words = commands.add_parser("words", help="every word in a stretch, with its time")
    words.add_argument("transcript")
    words.add_argument("--from", dest="start", required=True)
    words.add_argument("--to", dest="end", required=True)
    words.set_defaults(run=cmd_words)

    find = commands.add_parser("find", help="where a phrase is said")
    find.add_argument("transcript")
    find.add_argument("phrase")
    find.set_defaults(run=cmd_find)

    frames = commands.add_parser("frames", help="still pictures at given times")
    frames.add_argument("file")
    frames.add_argument("--at", required=True, help="times separated by commas, for example 12:40,31:05")
    frames.add_argument("--out-dir", required=True)
    frames.set_defaults(run=cmd_frames)

    cut = commands.add_parser("cut", help="cut one range, or several joined, into a new file")
    cut.add_argument("file")
    cut.add_argument("--ranges", required=True,
                     help="start-end, several separated by commas; seconds, m:ss or h:mm:ss")
    cut.add_argument("--out", required=True, help="where to save the clip")
    cut.add_argument("--pad-before", type=float, default=0.15,
                     help="seconds kept before each range so no word is clipped (default 0.15)")
    cut.add_argument("--pad-after", type=float, default=0.25,
                     help="seconds kept after each range so no word is clipped (default 0.25)")
    cut.add_argument("--preview", action="store_true",
                     help="a small file for watching only (720 high), not for editing")
    cut.add_argument("--wide", action="store_true",
                     help="for a longer video: fit the picture into a 16:9 frame (adds bars, never crops)")
    cut.set_defaults(run=cmd_cut)

    pending = commands.add_parser("pending", help="recordings already here that have not been clipped")
    pending.add_argument("--longform", default=os.path.join("content", "longform"),
                         help="the long-form folder (default: content/longform)")
    pending.set_defaults(run=cmd_pending)

    review = commands.add_parser("review-page", add_help=False,
                                 help="build the Approve / Deny page for the rough cuts; takes the "
                                      "options of review_page.py: --clips, --out, --title, --key, ...")
    review.set_defaults(run=cmd_review_page)

    args, extra = parser.parse_known_args()
    if args.command == "review-page":
        args.rest = extra          # handed on to review_page.py as they are
    elif extra:
        parser.error("unrecognized arguments: %s" % " ".join(extra))
    args.run(args)


if __name__ == "__main__":
    main()
