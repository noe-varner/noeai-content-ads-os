#!/usr/bin/env python3
"""
Turn a video link or a video/audio file into a plain-text transcript, on this computer.

Three commands:

  python3 transcribe.py check
      Says what is installed and what is missing. Changes nothing.

  python3 transcribe.py install
      Makes a private tools folder in the person's home folder and puts the
      missing tools in it. Only run after the person says yes.

  python3 transcribe.py run "<link or file path>" --out-dir reference/sources
      Writes one .txt file and prints where it is.

Every command ends with one line of JSON, so the agent can read the result.
Uses only the Python standard library, plus yt-dlp, ffmpeg and one Whisper
program when they are present.
"""

import argparse
import datetime
import importlib.util
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile

# The private tools folder. It sits outside the workspace so it is never
# shared, synced or mistaken for content.
TOOLS_DIR = os.path.join(os.path.expanduser("~"), ".noeai-tools")
VENV_DIR = os.path.join(TOOLS_DIR, "venv")
IS_WINDOWS = os.name == "nt"
VENV_BIN = os.path.join(VENV_DIR, "Scripts" if IS_WINDOWS else "bin")
VENV_PYTHON = os.path.join(VENV_BIN, "python.exe" if IS_WINDOWS else "python")

MEDIA_EXTS = (".mp4", ".mov", ".m4v", ".mkv", ".webm", ".mp3", ".m4a", ".wav",
              ".aac", ".ogg", ".opus", ".flac", ".aiff", ".aif")

DEFAULT_MODELS = {
    "mlx-whisper": "mlx-community/whisper-large-v3-turbo",
    "faster-whisper": "small",
    "openai-whisper": "small",
}


def finish(payload, code=0):
    """Print the one-line JSON result and stop."""
    print(json.dumps(payload, ensure_ascii=False))
    sys.exit(code)


def is_apple_silicon():
    return platform.system() == "Darwin" and platform.machine() == "arm64"


def in_tools_python():
    try:
        return os.path.realpath(sys.prefix) == os.path.realpath(VENV_DIR)
    except OSError:
        return False


def has_module(name):
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def find_program(name):
    """Look in the private tools folder first, then the normal places."""
    exe = name + (".exe" if IS_WINDOWS else "")
    local = os.path.join(VENV_BIN, exe)
    if os.path.exists(local):
        return local
    return shutil.which(name)


def ytdlp_command():
    """How to call yt-dlp from here, or None."""
    if has_module("yt_dlp"):
        return [sys.executable, "-m", "yt_dlp"]
    prog = find_program("yt-dlp")
    return [prog] if prog else None


def whisper_engine(have_ffmpeg):
    """The Whisper program this Python can use, or None."""
    if has_module("mlx_whisper") and is_apple_silicon() and have_ffmpeg:
        return "mlx-whisper"
    if has_module("faster_whisper"):
        return "faster-whisper"
    if has_module("whisper") and have_ffmpeg:
        return "openai-whisper"
    return None


def status():
    ffmpeg = find_program("ffmpeg")
    engine = whisper_engine(bool(ffmpeg))
    ytdlp = ytdlp_command()
    missing = []
    if not ytdlp:
        missing.append("yt-dlp")
    if not engine:
        missing.append("whisper")
    return {
        "python": platform.python_version(),
        "apple_silicon": is_apple_silicon(),
        "tools_folder": TOOLS_DIR,
        "tools_folder_exists": os.path.exists(VENV_PYTHON),
        "yt_dlp": bool(ytdlp),
        "ffmpeg": bool(ffmpeg),
        "whisper": engine,
        "missing": missing,
        "can_read_links": bool(ytdlp),
        "can_transcribe_files": bool(engine),
    }


def hop_to_tools_python():
    """If the private tools folder exists, carry on inside it."""
    if in_tools_python() or not os.path.exists(VENV_PYTHON):
        return
    result = subprocess.run([VENV_PYTHON, os.path.abspath(__file__)] + sys.argv[1:])
    sys.exit(result.returncode)


# ---------------------------------------------------------------- install

def pip_install(packages):
    cmd = [VENV_PYTHON, "-m", "pip", "install", "--upgrade", "--quiet"] + packages
    return subprocess.run(cmd).returncode == 0


def cmd_install(_args):
    os.makedirs(TOOLS_DIR, exist_ok=True)
    if not os.path.exists(VENV_PYTHON):
        made = subprocess.run([sys.executable, "-m", "venv", VENV_DIR])
        if made.returncode != 0 or not os.path.exists(VENV_PYTHON):
            finish({"ok": False, "error": "could_not_make_tools_folder",
                    "say": "The tools folder could not be made. Ask the person to paste a transcript."}, 1)
    pip_install(["pip"])

    installed, failed = [], []
    if pip_install(["yt-dlp"]):
        installed.append("yt-dlp")
    else:
        failed.append("yt-dlp")

    have_ffmpeg = bool(shutil.which("ffmpeg"))
    engine = None
    # mlx-whisper is the fast one on Apple Silicon Macs, but it needs ffmpeg.
    if is_apple_silicon() and have_ffmpeg and pip_install(["mlx-whisper"]):
        engine = "mlx-whisper"
    # faster-whisper reads video and audio files by itself, with no ffmpeg.
    if not engine and pip_install(["faster-whisper"]):
        engine = "faster-whisper"
    if not engine and have_ffmpeg and pip_install(["openai-whisper"]):
        engine = "openai-whisper"
    if engine:
        installed.append(engine)
    else:
        failed.append("whisper")

    finish({"ok": not failed, "installed": installed, "failed": failed,
            "tools_folder": TOOLS_DIR,
            "note": "The speech model downloads the first time a file is transcribed."},
           0 if not failed else 1)


# ---------------------------------------------------------------- helpers

def is_url(text):
    return text.startswith("http://") or text.startswith("https://")


def is_youtube(url):
    return bool(re.search(r"(youtube\.com|youtu\.be)", url, re.I))


def slugify(text, fallback="transcript"):
    text = re.sub(r"[^\w\s-]", "", text or "", flags=re.UNICODE).strip().lower()
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text[:60].strip("-") or fallback


def run_quiet(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def login_hint(stderr):
    text = (stderr or "").lower()
    signs = ("login required", "log in", "sign in", "cookies", "rate-limit",
             "private", "not available", "requested content is not available")
    return any(sign in text for sign in signs)


def vtt_to_text(vtt):
    """Captions file to plain text. Auto captions repeat each line; drop repeats."""
    lines, last = [], None
    for raw in vtt.splitlines():
        line = raw.strip()
        if not line or line == "WEBVTT" or "-->" in line:
            continue
        if line.startswith(("Kind:", "Language:", "NOTE", "STYLE", "::cue")):
            continue
        if re.fullmatch(r"\d+", line):
            continue
        line = re.sub(r"<[^>]+>", "", line)
        line = line.replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<").replace("&nbsp;", " ")
        line = re.sub(r"\s+", " ", line).strip()
        if not line or line == last:
            continue
        lines.append(line)
        last = line
    return paragraphs(" ".join(lines))


def paragraphs(text, sentences_each=5):
    """Break one long block into short paragraphs so a person can read it."""
    text = re.sub(r"\s+", " ", text or "").strip()
    if not text:
        return ""
    parts = re.split(r"(?<=[.!?])\s+", text)
    if len(parts) < 2:
        words = text.split(" ")
        return "\n\n".join(" ".join(words[i:i + 90]) for i in range(0, len(words), 90))
    return "\n\n".join(" ".join(parts[i:i + sentences_each])
                       for i in range(0, len(parts), sentences_each))


# ---------------------------------------------------------------- links

def video_info(ytdlp, url):
    result = run_quiet(ytdlp + ["--dump-json", "--no-playlist", "--no-warnings", url])
    if result.returncode != 0:
        return None, result.stderr
    try:
        return json.loads(result.stdout.strip().splitlines()[-1]), ""
    except (ValueError, IndexError):
        return None, "could not read the video details"


def pick_caption_language(info, wanted):
    """Captions in the language the person actually speaks. Never a translation."""
    manual = info.get("subtitles") or {}
    auto = info.get("automatic_captions") or {}
    spoken = wanted or info.get("language")
    if spoken:
        for key in manual:
            if key == spoken or key.startswith(spoken + "-"):
                return key
    for key in auto:
        if key.endswith("-orig") and (not spoken or key.startswith(spoken)):
            return key
    if spoken and spoken in auto:
        return spoken
    return None


def youtube_captions(ytdlp, url, info, wanted, workdir):
    lang = pick_caption_language(info, wanted)
    if not lang:
        return None
    result = run_quiet(ytdlp + [
        "--skip-download", "--no-playlist", "--no-warnings",
        "--write-subs", "--write-auto-subs", "--sub-langs", lang,
        "--sub-format", "vtt", "-o", os.path.join(workdir, "captions.%(ext)s"), url])
    if result.returncode != 0:
        return None
    for name in sorted(os.listdir(workdir)):
        if name.endswith(".vtt"):
            with open(os.path.join(workdir, name), encoding="utf-8", errors="replace") as handle:
                text = vtt_to_text(handle.read())
            if len(text.split()) >= 20:
                return text
    return None


def download_audio(ytdlp, url, workdir):
    cmd = ytdlp + ["--no-playlist", "--no-warnings",
                   "-f", "bestaudio[ext=m4a]/bestaudio/best",
                   "-o", os.path.join(workdir, "media.%(ext)s")]
    ffmpeg = find_program("ffmpeg")
    if ffmpeg:
        cmd += ["--ffmpeg-location", os.path.dirname(ffmpeg)]
    result = run_quiet(cmd + [url])
    if result.returncode != 0:
        return None, result.stderr
    for name in sorted(os.listdir(workdir)):
        if name.startswith("media.") and not name.endswith((".part", ".ytdl")):
            return os.path.join(workdir, name), ""
    return None, "the download finished but no file was found"


# ---------------------------------------------------------------- whisper

def transcribe_file(path, engine, model, language):
    model = model or DEFAULT_MODELS[engine]
    if engine == "mlx-whisper":
        import mlx_whisper
        result = mlx_whisper.transcribe(path, path_or_hf_repo=model, language=language)
        return clean_tail(result.get("segments") or [], result.get("text") or "")
    if engine == "faster-whisper":
        from faster_whisper import WhisperModel
        try:
            whisper_model = WhisperModel(model, device="auto", compute_type="int8")
        except Exception:
            whisper_model = WhisperModel(model, device="cpu", compute_type="int8")
        segments, _info = whisper_model.transcribe(path, language=language, vad_filter=True)
        return " ".join(segment.text.strip() for segment in segments)
    import whisper
    result = whisper.load_model(model).transcribe(path, language=language)
    return clean_tail(result.get("segments") or [], result.get("text") or "")


def clean_tail(segments, text):
    """Whisper sometimes repeats one made-up line after the talking stops. Drop the repeats."""
    lines = [(seg.get("text") or "").strip() for seg in segments]
    lines = [line for line in lines if line]
    if not lines:
        return text
    while len(lines) >= 3 and lines[-1] == lines[-2] == lines[-3]:
        lines.pop()
    if len(lines) >= 2 and lines[-1] == lines[-2]:
        lines.pop()
    return " ".join(lines)


# ---------------------------------------------------------------- run

def unique_path(folder, slug):
    path = os.path.join(folder, slug + ".txt")
    count = 2
    while os.path.exists(path):
        path = os.path.join(folder, "%s-%d.txt" % (slug, count))
        count += 1
    return path


def save(text, out_dir, slug, source, method):
    os.makedirs(out_dir, exist_ok=True)
    path = unique_path(out_dir, slug)
    header = "Source: %s\nMade: %s, %s\n\n" % (source, datetime.date.today().isoformat(), method)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(header + text.strip() + "\n")
    return path


def cmd_run(args):
    hop_to_tools_python()
    source = args.source.strip()
    state = status()
    workdir = tempfile.mkdtemp(prefix="noeai-transcribe-")
    try:
        if is_url(source):
            ytdlp = ytdlp_command()
            if not ytdlp:
                finish({"ok": False, "error": "missing_tools", "missing": ["yt-dlp"],
                        "say": "The tool that reads video links is not installed."}, 1)
            info, err = video_info(ytdlp, source)
            if info is None:
                finish({"ok": False,
                        "error": "needs_login" if login_hint(err) else "link_not_readable",
                        "detail": (err or "").strip()[-400:],
                        "say": "This link could not be read from this computer."}, 1)
            title = info.get("title") or info.get("id") or "video"
            slug = slugify(args.name or title)

            if is_youtube(source) and not args.no_captions:
                text = youtube_captions(ytdlp, source, info, args.language, workdir)
                if text:
                    path = save(text, args.out_dir, slug, source,
                                "from the video's own captions on YouTube")
                    finish({"ok": True, "file": path, "method": "youtube-captions",
                            "words": len(text.split()), "title": title,
                            "note": "Captions are made by YouTube and can miss names and punctuation."})

            if not state["whisper"]:
                finish({"ok": False, "error": "missing_tools", "missing": ["whisper"],
                        "say": "The video has no captions to read and the transcription tool is not installed."}, 1)
            media, err = download_audio(ytdlp, source, workdir)
            if not media:
                finish({"ok": False,
                        "error": "needs_login" if login_hint(err) else "download_failed",
                        "detail": (err or "").strip()[-400:],
                        "say": "The video could not be downloaded to this computer."}, 1)
            label = source
        else:
            media = os.path.abspath(os.path.expanduser(source))
            if not os.path.isfile(media):
                finish({"ok": False, "error": "file_not_found", "detail": media,
                        "say": "That file was not found."}, 1)
            if not media.lower().endswith(MEDIA_EXTS):
                finish({"ok": False, "error": "not_a_video_or_audio_file", "detail": media,
                        "say": "That file is not a video or audio file."}, 1)
            if not state["whisper"]:
                finish({"ok": False, "error": "missing_tools", "missing": ["whisper"],
                        "say": "The transcription tool is not installed."}, 1)
            slug = slugify(args.name or os.path.splitext(os.path.basename(media))[0])
            title = os.path.basename(media)
            label = title

        engine = state["whisper"]
        try:
            text = transcribe_file(media, engine, args.model, args.language)
        except Exception as error:  # the model download or the audio decode can fail
            finish({"ok": False, "error": "transcription_failed", "detail": str(error)[-400:],
                    "say": "The transcription did not finish."}, 1)
        text = paragraphs(text)
        if len(text.split()) < 3:
            finish({"ok": False, "error": "no_speech_found",
                    "say": "No speech was found in this video. It may be music only."}, 1)
        path = save(text, args.out_dir, slug, label,
                    "transcribed on this computer with %s" % engine)
        finish({"ok": True, "file": path, "method": engine,
                "words": len(text.split()), "title": title})
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def cmd_check(_args):
    hop_to_tools_python()
    payload = status()
    payload["ok"] = True
    finish(payload)


def main():
    parser = argparse.ArgumentParser(description="Video or audio to a plain-text transcript.")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("check", help="say what is installed; changes nothing").set_defaults(run=cmd_check)
    commands.add_parser("install", help="install the missing tools in a private folder").set_defaults(run=cmd_install)

    run = commands.add_parser("run", help="make the transcript")
    run.add_argument("source", help="a video link, or the path to a video or audio file")
    run.add_argument("--out-dir", default=os.path.join("reference", "sources"),
                     help="folder for the .txt file (default: reference/sources)")
    run.add_argument("--name", help="name for the file, without .txt (default: the video's title)")
    run.add_argument("--language", help="two-letter language code such as en or es (default: detect it)")
    run.add_argument("--model", help="a different Whisper model (default depends on the program)")
    run.add_argument("--no-captions", action="store_true",
                     help="for YouTube: skip the video's own captions and transcribe the audio")
    run.set_defaults(run=cmd_run)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
