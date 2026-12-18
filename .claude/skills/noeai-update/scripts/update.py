#!/usr/bin/env python3
"""Check this workspace against the latest NoeAI Content & Ads OS and, only when
told to, bring the system files up to date. Standard library only.

  update.py check              what version is here, what is latest, what changed
  update.py plan               download the latest and list which files would change
  update.py apply              back up, then replace the system files listed by plan

It never touches the person's own files: reference/, content/, ads/, funnels/.
"""
import io, json, os, shutil, sys, tempfile, urllib.request, zipfile, filecmp, datetime

REPO = "noe-varner/noeai-content-ads-os"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
ZIP = f"https://github.com/{REPO}/archive/refs/heads/main.zip"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))

# The system: files that come from the download and that the person does not fill in.
SYSTEM_DIRS = [".claude/skills", ".claude/agents", "apps", "routines"]
SYSTEM_FILES = ["CLAUDE.md", "AGENTS.md", "README.md", "CHANGELOG.md", "START-HERE.md",
                "VERSION", "content/CONTEXT.md", "content/shortform/CONTEXT.md",
                "content/longform/CONTEXT.md", "ads/CONTEXT.md", "funnels/CONTEXT.md",
                "apps/CONTEXT.md", "routines/CONTEXT.md"]
# Never written, whatever happens.
PROTECTED = ("reference/", "content/", "ads/", "funnels/")


def out(obj):
    print(json.dumps(obj, indent=1)); sys.exit(0 if obj.get("ok", True) else 1)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "noeai-update"})
    return urllib.request.urlopen(req, timeout=60).read()


def vtuple(v):
    try: return tuple(int(x) for x in v.strip().split("."))
    except ValueError: return (0,)


def local_version():
    p = os.path.join(ROOT, "VERSION")
    if os.path.exists(p): return open(p).read().strip()
    return "0.0.0"  # a copy from before versions were written down


def changelog_since(text, since):
    """Return the changelog entries newer than `since`, newest first."""
    entries, cur = [], None
    for line in text.splitlines():
        if line.startswith("## "):
            ver = line[3:].split()[0]
            cur = {"version": ver, "heading": line[3:].strip(), "changes": []}
            entries.append(cur)
        elif cur is not None and line.strip().startswith("- "):
            cur["changes"].append(line.strip()[2:])
    return [e for e in entries if vtuple(e["version"]) > vtuple(since)]


def is_system(rel):
    if rel in SYSTEM_FILES: return True
    if any(rel.startswith(p) for p in PROTECTED): return False
    return any(rel == d or rel.startswith(d + "/") for d in SYSTEM_DIRS)


def fetch_latest(dest):
    z = zipfile.ZipFile(io.BytesIO(get(ZIP)))
    z.extractall(dest)
    return os.path.join(dest, z.namelist()[0].split("/")[0])


def diff(latest):
    new, changed = [], []
    for base, _, files in os.walk(latest):
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), latest).replace(os.sep, "/")
            if f in (".gitkeep", ".DS_Store") or not is_system(rel): continue
            mine = os.path.join(ROOT, rel)
            if not os.path.exists(mine): new.append(rel)
            elif not filecmp.cmp(mine, os.path.join(base, f), shallow=False): changed.append(rel)
    return sorted(new), sorted(changed)


def new_folders(latest):
    """Empty stage folders the latest version has and this workspace lacks."""
    missing = []
    for base, dirs, _ in os.walk(latest):
        for d in dirs:
            rel = os.path.relpath(os.path.join(base, d), latest).replace(os.sep, "/")
            if rel.startswith((".git", ".claude")): continue
            if not os.path.exists(os.path.join(ROOT, rel)): missing.append(rel)
    return sorted(missing)


def cmd_check():
    here = local_version()
    try:
        latest = get(RAW + "VERSION").decode().strip()
        log = get(RAW + "CHANGELOG.md").decode()
    except Exception as e:
        out({"ok": False, "error": "Could not reach the download page. Check the internet connection and try again.", "detail": str(e)[:200]})
    out({"ok": True, "installed": here, "latest": latest,
         "up_to_date": vtuple(here) >= vtuple(latest),
         "whats_new": changelog_since(log, here)})


def cmd_plan():
    with tempfile.TemporaryDirectory() as tmp:
        latest = fetch_latest(tmp)
        new, changed = diff(latest)
        out({"ok": True, "installed": local_version(),
             "latest": open(os.path.join(latest, "VERSION")).read().strip(),
             "new_files": new, "changed_files": changed, "new_folders": new_folders(latest),
             "never_touched": list(PROTECTED),
             "note": "Nothing has been changed. `apply` backs up every changed file first."})


def cmd_apply():
    with tempfile.TemporaryDirectory() as tmp:
        latest = fetch_latest(tmp)
        new, changed = diff(latest)
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
        backup = os.path.join(ROOT, ".noeai-backup", f"{local_version()}-{stamp}")
        for rel in changed:
            dst = os.path.join(backup, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(ROOT, rel), dst)
        for rel in new + changed:
            assert is_system(rel), rel
            dst = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(latest, rel), dst)
        made = []
        for rel in new_folders(latest):
            os.makedirs(os.path.join(ROOT, rel), exist_ok=True); made.append(rel)
        out({"ok": True, "now_on": local_version(), "added": new, "replaced": changed,
             "folders_made": made, "backup": os.path.relpath(backup, ROOT) if changed else None})


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    {"check": cmd_check, "plan": cmd_plan, "apply": cmd_apply}.get(cmd, cmd_check)()
