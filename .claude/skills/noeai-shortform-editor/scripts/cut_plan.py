#!/usr/bin/env python3
"""Plan a dead-space cut from the audio, then check the plan.

    python3 cut_plan.py RAW.mov
    python3 cut_plan.py RAW.mov --keep 0-6.2,14.5-61 --words words.json --json plan.json

What it does:
  1. Pulls the audio out of the video (macOS's built-in `afconvert`, or
     `ffmpeg` if you have it).
  2. Finds where you are talking: 50 ms windows louder than -42 dB.
  3. Any pause longer than 0.06 s becomes a cut. Each kept piece gets
     0.02 s of air before and 0.04 s after, so a join has about 0.06 s.
  4. Checks its own plan: the kept audio, joined, must have no stretch
     quieter than the threshold longer than 0.1 s. Anything it finds is
     listed so you can fix it by hand. It reads loudness only, so still
     listen to the joins: a loud breath counts as speech.

It prints each kept piece in seconds and in frames, ready to place in
ChatCut (sourceIn in microseconds, startFrame, durationFrames).

--words takes a word list so no cut lands inside a word. Either shape works:
  [{"word": "hi", "start": 0.5, "end": 0.7}, ...]                (seconds)
  [{"text": "hi", "startUs": 500000, "endUs": 700000, "wordIndex": 0}, ...]
      (ChatCut's inspect_asset transcriptRanges rows; rows without a
      wordIndex, which are silences and sentences, are skipped)

Needs only Python 3 (macOS asks to install Apple's free Command Line Tools
the first time you run python3). No other installs.
"""
import argparse, array, json, math, os, re, shutil, subprocess, sys, tempfile, wave

SR = 16000
WIN = 0.05     # window for finding speech
FINE = 0.01    # window for snapping edges and for the check


def extract_wav(src):
    fd, path = tempfile.mkstemp(suffix=".wav"); os.close(fd)
    if shutil.which("afconvert"):
        cmd = ["afconvert", "-f", "WAVE", "-d", "LEI16@%d" % SR, "-c", "1", src, path]
    elif shutil.which("ffmpeg"):
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
               "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", path]
    else:
        sys.exit("Neither afconvert (built into macOS) nor ffmpeg was found.")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or os.path.getsize(path) < 100:
        sys.exit("Could not read the audio from %s:\n%s" % (src, r.stderr.strip()))
    return path


def read_samples(path):
    w = wave.open(path)
    if w.getsampwidth() != 2 or w.getnchannels() != 1:
        sys.exit("Unexpected audio format after conversion.")
    rate = w.getframerate()
    a = array.array("h", w.readframes(w.getnframes())); w.close()
    if sys.byteorder == "big":
        a.byteswap()
    return a, rate


def highpass(a, rate, cutoff=150.0):
    """One-pole high-pass: removes room rumble so it is not read as speech."""
    rc = 1.0 / (2 * math.pi * cutoff); dt = 1.0 / rate; k = rc / (rc + dt)
    out = array.array("f", bytes(4 * len(a)))
    prev_x = prev_y = 0.0
    for i, x in enumerate(a):
        y = k * (prev_y + x - prev_x)
        out[i] = y; prev_x = x; prev_y = y
    return out


def levels(a, rate, win):
    step = max(1, int(win * rate)); out = []
    for i in range(0, len(a) - step + 1, step):
        seg = a[i:i + step]
        e = sum(x * x for x in seg) / len(seg) / (32768.0 ** 2)
        out.append(10 * math.log10(e + 1e-12))
    return out


def speech_spans(lv, thr, merge_gap):
    spans, cur = [], None
    for i, v in enumerate(lv):
        t = i * WIN
        if v >= thr:
            if cur is None:
                cur = [t, t + WIN]
            elif t - cur[1] > merge_gap + 1e-9:
                spans.append(cur); cur = [t, t + WIN]
            else:
                cur[1] = t + WIN
    if cur:
        spans.append(cur)
    return spans


def snap(spans, fine, thr):
    """Move each edge to the first/last loud 10 ms window near it."""
    n = len(fine); out = []
    for s, e in spans:
        i0 = max(0, int(s / FINE) - 5); i1 = min(n, int(s / FINE) + 10)
        start = next((i * FINE for i in range(i0, i1) if fine[i] >= thr), s)
        j0 = min(n - 1, int(e / FINE) + 5); j1 = max(0, int(e / FINE) - 10)
        end = next(((j + 1) * FINE for j in range(j0, j1, -1) if fine[j] >= thr), e)
        if end > start:
            out.append([start, end])
    return out


def load_words(path):
    """Spoken words only. ChatCut rows for silences and whole sentences have
    no wordIndex; using them would protect every pause and cancel the cut."""
    rows = json.load(open(path))
    if isinstance(rows, dict):
        rows = rows.get("words") or rows.get("rows") or rows.get("segments") or []
    words = []
    for r in rows:
        if "startUs" in r:
            if "wordIndex" in r and str(r.get("text", "")).strip():
                words.append((r["startUs"] / 1e6, r["endUs"] / 1e6))
        elif "start" in r and str(r.get("word", r.get("text", ""))).strip():
            words.append((float(r["start"]), float(r["end"])))
    return words


def keep_whole_words(spans, words, min_overlap=0.05):
    """Join two pieces when a word reaches at least min_overlap into the cut
    between them (a word that starts or ends inside the cut, or spans it).
    Transcript word edges are padded a little, so a smaller overlap is ignored."""
    out = []
    for sp in spans:
        if out:
            gap_s, gap_e = out[-1][1], sp[0]
            if any(min(we, gap_e) - max(ws, gap_s) >= min_overlap for ws, we in words):
                out[-1][1] = sp[1]; continue
        out.append(list(sp))
    return out


def plan_pieces(spans, keep, total, pre, tail):
    """Clip the speech to each keep range, in the order given, then add the
    air, never past the keep edges (so no sound from a take next door gets
    in). Set each keep range about 0.1 s wider than the words it holds."""
    out = []
    for ks, ke in keep:
        group = []
        for s, e in spans:
            a, b = max(s, ks), min(e, ke)
            if b - a > 0.02:
                a2 = max(ks, a - pre); b2 = min(ke, b + tail)
                if group and a2 <= group[-1][1]:
                    group[-1][1] = max(group[-1][1], b2)
                else:
                    group.append([a2, b2])
        out.extend(group)
    return out


def check(spans, fine, thr, max_gap):
    """Join the kept pieces and list any pause longer than max_gap."""
    problems, run, t_out = [], 0, 0.0
    for s, e in spans:
        for i in range(int(round(s / FINE)), int(round(e / FINE))):
            quiet = i >= len(fine) or fine[i] < thr
            if quiet:
                run += 1
            else:
                if run * FINE > max_gap + 1e-9:
                    problems.append((round(t_out - run * FINE, 2), round(run * FINE, 2)))
                run = 0
            t_out += FINE
    if run * FINE > max_gap + 1e-9:
        problems.append((round(t_out - run * FINE, 2), round(run * FINE, 2)))
    return problems


def parse_time(t):
    """Seconds from '75.5', '1:15.5' (minutes:seconds) or '0:01:15.5' (hours:minutes:seconds)."""
    parts = t.strip().split(":")
    if not 1 <= len(parts) <= 3 or any(not re.fullmatch(r"\d+", p.strip()) for p in parts[:-1]) \
            or not re.fullmatch(r"\d+(\.\d*)?|\.\d+", parts[-1].strip()):
        raise ValueError(t)
    seconds = 0.0
    for p in parts:
        seconds = seconds * 60 + float(p)
    return seconds


def parse_ranges(s, total):
    """'0-6.2,14.5-61' or '0:00-0:06.2,0:14.5-1:01'. Kept in the order given."""
    if not s:
        return [(0.0, total)]
    out = []
    for part in s.split(","):
        if not part.strip():
            continue
        try:
            a, b = part.split("-")
            a, b = parse_time(a), parse_time(b)
        except ValueError:
            sys.exit("Could not read the range '%s'. Write it as start-end in seconds (14.5-61), minutes:seconds (0:14.5-1:01) or hours:minutes:seconds (0:41:12.4-0:41:58)." % part.strip())
        if b <= a:
            sys.exit("The range '%s' ends before it starts." % part.strip())
        if a >= total:
            sys.exit("The range '%s' starts after the end of this file, which is %.1f s long. If this file is a rough cut "
                     "from a longer recording, its times start at 0: leave --keep out to use all of it, or give times "
                     "counted from the start of this file, not of the recording." % (part.strip(), total))
        out.append((a, b))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--threshold-db", type=float, default=-42.0)
    ap.add_argument("--merge-gap", type=float, default=0.06)
    ap.add_argument("--pre", type=float, default=0.02)
    ap.add_argument("--tail", type=float, default=0.04)
    ap.add_argument("--max-gap", type=float, default=0.10, help="longest pause the check allows")
    ap.add_argument("--keep", help="only these source ranges, in playing order, e.g. 0-6.2,14.5-61 or 0:00-0:06.2,0:14.5-1:01 (one hook take + the body)")
    ap.add_argument("--words", help="word list JSON so no cut lands inside a word")
    ap.add_argument("--json", help="write the plan here")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        sys.exit("No such file: %s" % args.video)
    wav = extract_wav(args.video)
    try:
        raw, rate = read_samples(wav)
    finally:
        os.remove(wav)
    total = len(raw) / float(rate)
    hp = highpass(raw, rate)
    coarse = levels(hp, rate, WIN); fine = levels(hp, rate, FINE)
    thr = args.threshold_db

    spans = speech_spans(coarse, thr, args.merge_gap)
    spans = snap(spans, fine, thr)
    if args.words:
        spans = keep_whole_words(spans, load_words(args.words))
    spans = plan_pieces(spans, parse_ranges(args.keep, total), total, args.pre, args.tail)
    if not spans:
        sys.exit("No speech found above %.0f dB. Try --threshold-db -48 for a quiet recording." % thr)

    fps = args.fps; frame = 0; items = []
    print("Source %.2f s. Threshold %.0f dB. %d pieces kept:\n" % (total, thr, len(spans)))
    print("  #   source in   source out   startFrame   durationFrames")
    for n, (s, e) in enumerate(spans, 1):
        dur = max(1, int(round((e - s) * fps)))
        items.append({"sourceInUs": int(round(s * 1e6)), "startFrame": frame, "durationFrames": dur,
                      "sourceStart": round(s, 3), "sourceEnd": round(e, 3)})
        print("  %-3d %9.3f   %10.3f   %10d   %14d" % (n, s, e, frame, dur))
        frame += dur
    print("\nCut length: %.2f s (%d frames at %g fps), from %.2f s." % (frame / fps, frame, fps, total))

    problems = check(spans, fine, thr, args.max_gap)
    if problems:
        print("\nCHECK: %d stretch(es) quieter than %.0f dB and longer than %.2f s are still in the cut (time in the cut, length):" % (len(problems), thr, args.max_gap))
        for t, d in problems:
            print("  at %.2f s, %.2f s long" % (t, d))
        print("Split those by hand: end the piece 0.04 s after the last word, start the next 0.02 s before the next word.")
    else:
        print("\nCHECK: passed. No stretch quieter than %.0f dB lasts over %.2f s in the cut." % (thr, args.max_gap))
    print("This check reads loudness only: a breath or room noise louder than the threshold counts as speech. Listen to every join.")

    if args.json:
        json.dump({"video": os.path.abspath(args.video), "fps": fps, "thresholdDb": thr,
                   "items": items, "problems": problems}, open(args.json, "w"), indent=1)
        print("Plan saved to %s" % args.json)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
