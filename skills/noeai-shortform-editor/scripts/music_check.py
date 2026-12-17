#!/usr/bin/env python3
"""Check that the final has music and the no-music version does not.

    python3 music_check.py FINAL.mp4 NO_MUSIC.mp4

Both files must come from the same edit, final first. How it decides:
  1. It lines the two soundtracks up (a separate export can start a few
     milliseconds apart).
  2. It subtracts one from the other. The voice cancels out; what is left
     is the music. Music sits around -40 to -25 dB; nothing left (-60 dB
     or lower) means the two are the same.
  3. It looks at the quietest moments (pauses and breaths). There the
     final must be louder, because the music plays under them.

  OK    something is left after subtracting, and the final is louder in the
        quiet moments.
  FAIL  the two sound the same: the music was dropped (Edits does this
        silently when licensed music runs past 60 seconds), never added, or is
        still on in both. Play the final to tell which.
  FAIL  the no-music file is the louder one: the files are the wrong way round.
  UNSURE (exit 2) anything else: watch both with sound on.

Needs only Python 3 and macOS's built-in `afconvert` (or ffmpeg).
"""
import array, math, os, shutil, subprocess, sys, tempfile, wave

SR = 16000
WIN = 0.01          # 10 ms loudness windows
MAX_SHIFT = 1.0     # largest offset between the two files searched (s)
SAME_DB = -60.0     # a difference this low means the two files are the same
MUSIC_DB = -45.0    # a difference this high means music is there
LIFT_DB = 2.0       # the final must be this much louder in the quiet moments


def samples(src):
    fd, path = tempfile.mkstemp(suffix=".wav"); os.close(fd)
    if shutil.which("afconvert"):
        cmd = ["afconvert", "-f", "WAVE", "-d", "LEI16@%d" % SR, "-c", "1", src, path]
    elif shutil.which("ffmpeg"):
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
               "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", path]
    else:
        sys.exit("Neither afconvert (built into macOS) nor ffmpeg was found.")
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        if r.returncode != 0:
            sys.exit("Could not read the audio from %s:\n%s" % (src, r.stderr.strip()))
        w = wave.open(path); a = array.array("h", w.readframes(w.getnframes())); w.close()
    finally:
        os.remove(path)
    if sys.byteorder == "big":
        a.byteswap()
    return a


def envelope(a):
    step = int(WIN * SR); out = []
    for i in range(0, len(a) - step + 1, step):
        seg = a[i:i + step]
        e = sum(x * x for x in seg) / len(seg) / (32768.0 ** 2)
        out.append(10 * math.log10(e + 1e-12))
    return out


def best_shift(fa, fb):
    """Offset (in windows) that lines b up with a, from the loudness curves."""
    n = min(len(fa), len(fb), int(30 / WIN))
    if n < 50:
        return 0
    ma = sum(fa[:n]) / n; mb = sum(fb[:n]) / n
    da = [x - ma for x in fa[:n]]; db_ = [x - mb for x in fb[:n]]
    best, best_k = None, 0
    m = int(MAX_SHIFT / WIN)
    for k in range(-m, m + 1):
        s = 0.0
        for i in range(max(0, -k), min(n, n - k)):
            s += da[i] * db_[i + k]
        if best is None or s > best:
            best, best_k = s, k
    return best_k


def fine_shift(a, b, coarse):
    """Refine the offset to the sample, on one loud second of a."""
    step = int(WIN * SR); base = coarse * step
    n = len(a); seg = SR  # half of it is used, every sample
    start = max(SR, min(n - 2 * SR, n // 3))
    if start + seg > n:
        return base
    best, best_s = None, base
    for s in range(base - step, base + step + 1):
        if start + s < 0 or start + s + seg > len(b):
            continue
        acc = 0
        for i in range(start, start + seg // 2):
            acc += a[i] * b[i + s]
        if best is None or acc > best:
            best, best_s = acc, s
    return best_s


def db_of(sumsq, n):
    return 10 * math.log10(sumsq / max(1, n) / (32768.0 ** 2) + 1e-12)


def power_mean_db(values):
    if not values:
        return -120.0
    return 10 * math.log10(sum(10 ** (v / 10) for v in values) / len(values) + 1e-12)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for f in sys.argv[1:]:
        if not os.path.isfile(f):
            sys.exit("No such file: %s" % f)
    a, b = samples(sys.argv[1]), samples(sys.argv[2])
    if len(a) < SR or len(b) < SR:
        sys.exit("One of the files has less than a second of sound.")
    if abs(len(a) - len(b)) > SR:
        print("Warning: the two files differ in length by %.1f s. Are they the same edit?" % (abs(len(a) - len(b)) / float(SR)))
    fa, fb = envelope(a), envelope(b)
    shift = fine_shift(a, b, best_shift(fa, fb))
    lo, hi = max(0, -shift), min(len(a), len(b) - shift)
    diff = 0
    for i in range(lo, hi):
        d = a[i] - b[i + shift]
        diff += d * d
    diff_db = db_of(diff, hi - lo)

    k = int(round(shift / (WIN * SR)))
    pairs = [(fa[i], fb[i + k]) for i in range(len(fa)) if 0 <= i + k < len(fb)]
    # Pick the quiet moments by both files together, so neither is favoured.
    quiet = sorted(pairs, key=lambda p: p[0] + p[1])[:max(1, len(pairs) // 10)]
    f_q = power_mean_db([p[0] for p in quiet]); n_q = power_mean_db([p[1] for p in quiet])

    print("Lined up with an offset of %.1f ms." % (shift * 1000.0 / SR))
    print("Left after subtracting (the music): %.1f dB." % diff_db)
    print("Quietest moments: final %.1f dB, no-music %.1f dB." % (f_q, n_q))
    if diff_db <= SAME_DB:
        print("FAIL: the two files sound the same. Play the final: if there is no music, it was dropped "
              "(trim the music to end before 60 seconds and export again); if there is music, it is still "
              "on in the no-music version (set its volume to 0 and export that one again).")
        return 1
    if f_q < n_q - LIFT_DB:
        print("FAIL: the second file is the louder one. Put the final first and the no-music version second.")
        return 1
    if diff_db >= MUSIC_DB and f_q - n_q >= LIFT_DB:
        print("OK: the final has music and the no-music version doesn't.")
        return 0
    print("UNSURE: the numbers don't settle it. Watch both with sound on.")
    return 2


if __name__ == "__main__":
    sys.exit(main())
