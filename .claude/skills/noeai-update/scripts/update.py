#!/usr/bin/env python3
"""Check this workspace against the latest NoeAI Content & Ads OS and, only when
told to, bring the system files up to date. Standard library only.

  update.py check              what version is here, what is latest, what changed
  update.py plan               download the latest once, keep that download, and list which files would change
  update.py apply              back up, then replace the system files, from the download plan kept

It never writes a file inside the person's own folders: reference/, content/, ads/, funnels/.
Not even a map file (CONTEXT.md) there. When the latest version has a newer map file for one of
those folders, plan and apply say so and a copy is kept beside the backup for the person to read.
The only thing ever added inside them is a new, empty folder.

apply installs exactly the download that plan looked at, so what the person said yes to is what
they get even if a newer version came out in between. With no plan, or one older than a day, apply stops.
"""
import io, json, os, shutil, sys, tempfile, time, urllib.request, zipfile, filecmp, datetime

REPO = "noe-varner/noeai-content-ads-os"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
ZIP = f"https://github.com/{REPO}/archive/refs/heads/main.zip"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))

# The system: files that come from the download and that the person does not fill in.
SYSTEM_DIRS = [".claude/skills", ".claude/agents", "apps", "routines"]
SYSTEM_FILES = ["CLAUDE.md", "AGENTS.md", "README.md", "CHANGELOG.md", "START-HERE.md",
                "VERSION", "apps/CONTEXT.md", "routines/CONTEXT.md"]
# The person's own folders. No file in them is ever written, whatever happens.
PROTECTED = ("reference/", "content/", "ads/", "funnels/")
# The download plan looked at, kept for apply. Inside the backup folder, which is the updater's own.
PENDING = os.path.join(ROOT, ".noeai-backup", "pending")
PLAN_GOOD_FOR_HOURS = 24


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
    if os.path.exists(p): return open(p, encoding="utf-8").read().strip()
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


def is_protected(rel):
    return any(rel == p.rstrip("/") or rel.startswith(p) for p in PROTECTED)


def is_system(rel):
    if is_protected(rel): return False          # checked first: nothing below can let a protected file through
    if rel in SYSTEM_FILES: return True
    return any(rel == d or rel.startswith(d + "/") for d in SYSTEM_DIRS)


def inside_root(rel):
    """The place in this workspace for rel, or None if it would land outside it or inside a protected folder."""
    root = os.path.realpath(ROOT)
    dst = os.path.realpath(os.path.join(root, rel))
    try:
        if os.path.commonpath([root, dst]) != root: return None
    except ValueError:
        return None
    if is_protected(os.path.relpath(dst, root).replace(os.sep, "/")): return None   # e.g. a link into reference/
    return dst


def unpack(zip_bytes, dest):
    z = zipfile.ZipFile(io.BytesIO(zip_bytes))
    z.extractall(dest)
    commit = (z.comment or b"").decode("ascii", "replace").strip()   # GitHub writes the commit id here
    return os.path.join(dest, z.namelist()[0].split("/")[0]), commit


def read_version(latest):
    return open(os.path.join(latest, "VERSION"), encoding="utf-8").read().strip()


def diff(latest):
    """(new system files, changed system files, newer map files in the person's folders that are left alone)."""
    new, changed, maps = [], [], []
    for base, _, files in os.walk(latest):
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), latest).replace(os.sep, "/")
            if f in (".gitkeep", ".DS_Store"): continue
            mine = os.path.join(ROOT, rel)
            if is_protected(rel):
                # Reported, never written. Only map files: the rest of these folders is the person's own work.
                if f == "CONTEXT.md" and not rel.startswith("reference/") and (
                        not os.path.exists(mine) or not filecmp.cmp(mine, os.path.join(base, f), shallow=False)):
                    maps.append(rel)
                continue
            if not is_system(rel): continue
            if not os.path.exists(mine): new.append(rel)
            elif not filecmp.cmp(mine, os.path.join(base, f), shallow=False): changed.append(rel)
    return sorted(new), sorted(changed), sorted(maps)


def new_folders(latest):
    """Empty stage folders the latest version has and this workspace lacks."""
    missing = []
    for base, dirs, _ in os.walk(latest):
        for d in dirs:
            rel = os.path.relpath(os.path.join(base, d), latest).replace(os.sep, "/")
            if rel.startswith((".git", ".claude")): continue
            if rel == ".noeai-backup" or rel.startswith(".noeai-backup/"): continue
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


MAPS_NOTE = ("These map files are inside the person's own folders, so the update leaves them as they are. "
             "Tell the person they have a newer version, and what it adds. Never copy them in for them.")


def cmd_plan():
    try:
        zip_bytes = get(ZIP)
    except Exception as e:
        out({"ok": False, "error": "Could not reach the download page. Check the internet connection and try again. Nothing was changed.", "detail": str(e)[:200]})
    with tempfile.TemporaryDirectory() as tmp:
        latest, commit = unpack(zip_bytes, tmp)
        new, changed, maps = diff(latest)
        version = read_version(latest)
        # Keep this exact download for apply, so what is installed is what was planned.
        shutil.rmtree(PENDING, ignore_errors=True)
        os.makedirs(PENDING, exist_ok=True)
        with open(os.path.join(PENDING, "latest.zip"), "wb") as fh: fh.write(zip_bytes)
        with open(os.path.join(PENDING, "plan.json"), "w", encoding="utf-8") as fh:
            json.dump({"version": version, "commit": commit, "planned_at": time.time()}, fh)
        out({"ok": True, "installed": local_version(), "latest": version, "commit": commit,
             "new_files": new, "changed_files": changed, "new_folders": new_folders(latest),
             "never_touched": list(PROTECTED),
             "map_files_left_alone": maps, "map_files_note": MAPS_NOTE if maps else None,
             "note": "Nothing has been changed. `apply` installs this same download (kept for a day) "
                     "and backs up every changed file first."})


def pending_plan():
    """(zip bytes, plan) for the download plan kept, or stop with what to do."""
    try:
        with open(os.path.join(PENDING, "plan.json"), encoding="utf-8") as fh: plan = json.load(fh)
        with open(os.path.join(PENDING, "latest.zip"), "rb") as fh: zip_bytes = fh.read()
    except (OSError, ValueError):
        out({"ok": False, "error": "Run `plan` first, and show the person what would change. `apply` only installs what `plan` looked at. Nothing was changed."})
    if time.time() - float(plan.get("planned_at") or 0) > PLAN_GOOD_FOR_HOURS * 3600:
        out({"ok": False, "error": "The plan is more than a day old. Run `plan` again and show the person what would change now. Nothing was changed."})
    return zip_bytes, plan


def cmd_apply():
    zip_bytes, plan = pending_plan()
    with tempfile.TemporaryDirectory() as tmp:
        latest, commit = unpack(zip_bytes, tmp)
        if read_version(latest) != plan.get("version") or commit != plan.get("commit"):
            out({"ok": False, "error": "The kept download does not match the plan. Run `plan` again. Nothing was changed."})
        new, changed, maps = diff(latest)
        # Every place is checked before anything is written.
        places = {}
        for rel in new + changed:
            dst = inside_root(rel) if is_system(rel) else None
            if not dst:
                out({"ok": False, "error": "Stopped before changing anything: one file would be written outside the system files.", "file": rel})
            places[rel] = dst
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
        was = local_version()
        backup = os.path.join(ROOT, ".noeai-backup", f"{was}-{stamp}")
        for rel in changed:
            dst = os.path.join(backup, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(places[rel], dst)
        # Newer map files for the person's folders: a copy to read, beside the backup. Their own are not touched.
        for rel in maps:
            dst = os.path.join(backup, "newer-map-files", rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(latest, rel), dst)
        for rel in new + changed:
            dst = places[rel]
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            # Written beside the file first, then swapped in, so a copy that stops half way leaves the old file whole.
            part = dst + ".noeai-new"
            shutil.copy2(os.path.join(latest, rel), part)
            os.replace(part, dst)
        made = []
        for rel in new_folders(latest):
            os.makedirs(os.path.join(ROOT, rel), exist_ok=True); made.append(rel)
        shutil.rmtree(PENDING, ignore_errors=True)
        out({"ok": True, "was_on": was, "now_on": local_version(), "commit": commit, "added": new, "replaced": changed,
             "folders_made": made, "backup": os.path.relpath(backup, ROOT) if (changed or maps) else None,
             "map_files_left_alone": maps,
             "newer_map_files_kept_in": os.path.relpath(os.path.join(backup, "newer-map-files"), ROOT) if maps else None,
             "map_files_note": MAPS_NOTE if maps else None})


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    {"check": cmd_check, "plan": cmd_plan, "apply": cmd_apply}.get(cmd, cmd_check)()
