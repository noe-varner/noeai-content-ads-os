#!/usr/bin/env python3
"""Check this workspace against the latest NoeAI Content & Ads OS and, only when
told to, bring the system files up to date. Standard library only.

  update.py check              what version is here, what is latest, what changed
  update.py plan               download the latest once, keep that download, and list which files would change
  update.py apply <plan id>    back up, then replace the system files, from the download that plan kept

It never writes a file inside the person's own folders: reference/, content/, ads/, funnels/.
Not even a map file (CONTEXT.md) there. When the latest version has a newer map file for one of
those folders, plan and apply say so and a copy is kept beside the backup for the person to read.
The only thing ever added inside them is a new, empty folder.

apply installs exactly the download that plan looked at, so what the person said yes to is what
they get even if a newer version came out in between. With no plan, or one older than a day, apply stops.
It also stops if a file on the plan's list was edited since, or the list would now be different.
It never writes or deletes through a link, and removes only the two files it kept for a plan.
"""
import io, json, os, re, shutil, sys, tempfile, time, urllib.request, zipfile, filecmp, datetime, hashlib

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
# The updater's own folder: backups, and each download `plan` looked at, kept for `apply` in its own
# folder `pending-<plan id>` holding exactly the two PLAN_FILES.
BACKUP = os.path.join(ROOT, ".noeai-backup")
PENDING_PREFIX = "pending-"
PLAN_FILES = ("latest.zip", "plan.json")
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


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()


def linked_part(rel):
    """The first part of rel, below the workspace folder, that is a link. None when no part is."""
    cur = ROOT
    for part in rel.split("/"):
        cur = os.path.join(cur, part)
        if os.path.islink(cur): return os.path.relpath(cur, ROOT).replace(os.sep, "/")
    return None


def inside_root(rel, system=True):
    """The place in this workspace for rel, or None if it must not be written: it would land outside
    the workspace, any part of its path is a link, or (system=True) it is not a system file."""
    parts = rel.split("/")
    if not rel or os.path.isabs(rel) or any(p in ("", ".", "..") for p in parts): return None
    if linked_part(rel): return None             # a link could send the write anywhere, so none is followed
    root = os.path.realpath(ROOT)
    dst = os.path.realpath(os.path.join(root, rel))
    try:
        if os.path.commonpath([root, dst]) != root: return None
    except ValueError:
        return None
    if system and not is_system(os.path.relpath(dst, root).replace(os.sep, "/")): return None
    return dst


def check_places(new, changed, folders):
    """Every place an update would write, checked before anything is written. Stops on the first bad one."""
    places = {}
    for rel in new + changed:
        dst = inside_root(rel)
        if not dst:
            link = linked_part(rel)
            out({"ok": False, "file": rel, "link": link,
                 "error": ("Stopped before changing anything: `%s` is a link to somewhere else, and an update never writes through a link. "
                           "Tell the person; if they did not make it, it can be deleted and the update run again." % link) if link else
                          "Stopped before changing anything: one file would be written outside the system files."})
        places[rel] = dst
    for rel in folders:
        if not inside_root(rel, system=False):
            out({"ok": False, "file": rel, "link": linked_part(rel),
                 "error": "Stopped before changing anything: a new folder would be made through a link or outside this workspace."})
    return places


def backup_home():
    """The updater's own folder, made if missing. Never a link: a link would put the download and the backups somewhere else."""
    if os.path.islink(BACKUP) or (os.path.exists(BACKUP) and not os.path.isdir(BACKUP)):
        out({"ok": False, "error": "Stopped: `.noeai-backup` in this folder is a link or a file, not a plain folder. The update keeps its "
                                   "download and its backups there and does not follow a link. Move or rename it, then run `plan` again. Nothing was changed."})
    os.makedirs(BACKUP, exist_ok=True)
    return BACKUP


def is_plan_folder(name):
    path = os.path.join(BACKUP, name)
    return (name == "pending" or name.startswith(PENDING_PREFIX)) and os.path.isdir(path) and not os.path.islink(path)


def clear_plan(name):
    """Remove one kept plan: only the two files the updater wrote there, then the folder if that left it empty."""
    if not is_plan_folder(name): return
    path = os.path.join(BACKUP, name)
    for f in PLAN_FILES:
        try: os.unlink(os.path.join(path, f))
        except OSError: pass
    try: os.rmdir(path)
    except OSError: pass


def kept_plans():
    """{plan id: planned_at} for every plan kept here."""
    found = {}
    for name in os.listdir(BACKUP):
        if not (name.startswith(PENDING_PREFIX) and is_plan_folder(name)): continue
        try:
            with open(os.path.join(BACKUP, name, "plan.json"), encoding="utf-8") as fh: found[name[len(PENDING_PREFIX):]] = float(json.load(fh).get("planned_at") or 0)
        except (OSError, ValueError, AttributeError, TypeError):
            found[name[len(PENDING_PREFIX):]] = 0.0
    return found


def state_of(new, changed):
    """What the plan would do to each file, and what that file holds now."""
    files = {rel: {"action": "add", "now": None} for rel in new}
    files.update({rel: {"action": "replace", "now": sha(os.path.join(ROOT, rel))} for rel in changed})
    return files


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
    backup_home()
    try:
        zip_bytes = get(ZIP)
    except Exception as e:
        out({"ok": False, "error": "Could not reach the download page. Check the internet connection and try again. Nothing was changed.", "detail": str(e)[:200]})
    with tempfile.TemporaryDirectory() as tmp:
        latest, commit = unpack(zip_bytes, tmp)
        new, changed, maps = diff(latest)
        folders = new_folders(latest)
        check_places(new, changed, folders)
        version = read_version(latest)
        # Plans past their day, and the folder older versions of this script used, are cleared. A plan still
        # good is left: the person may be about to say yes to it, and `apply` names the plan it installs.
        now = time.time()
        clear_plan("pending")
        waiting = []
        for pid, at in kept_plans().items():
            if now - at > PLAN_GOOD_FOR_HOURS * 3600: clear_plan(PENDING_PREFIX + pid)
            else: waiting.append(pid)
        # Keep this exact download for apply, in a folder made new for this plan, so what is installed is what was planned.
        pending = tempfile.mkdtemp(prefix=PENDING_PREFIX, dir=BACKUP)
        plan_id = os.path.basename(pending)[len(PENDING_PREFIX):]
        with open(os.path.join(pending, "latest.zip"), "wb") as fh: fh.write(zip_bytes)
        with open(os.path.join(pending, "plan.json"), "w", encoding="utf-8") as fh:
            json.dump({"plan_id": plan_id, "version": version, "commit": commit, "planned_at": now,
                       "archive_sha256": hashlib.sha256(zip_bytes).hexdigest(),
                       "files": state_of(new, changed), "new_folders": folders}, fh, indent=1)
        out({"ok": True, "plan_id": plan_id, "installed": local_version(), "latest": version, "commit": commit,
             "new_files": new, "changed_files": changed, "new_folders": folders,
             "never_touched": list(PROTECTED),
             "map_files_left_alone": maps, "map_files_note": MAPS_NOTE if maps else None,
             "earlier_plans_still_kept": sorted(waiting),
             "note": "Nothing has been changed. `apply %s` installs this same download (kept for a day) and backs up every "
                     "changed file first. It stops if any file on this list was edited, or the list would be different, since this plan." % plan_id})


def pending_plan(plan_id):
    """(zip bytes, plan) for the kept plan with this id, or stop with what to do."""
    again = " Run `plan` again, show the person what would change now, and ask again. Nothing was changed."
    backup_home()
    if not plan_id or not re.fullmatch(r"[A-Za-z0-9_]{4,40}", plan_id):
        out({"ok": False, "plans_kept": sorted(kept_plans()),
             "error": "`apply` needs the plan id that `plan` returned, the one the person said yes to: `update.py apply <plan id>`. "
                      "If you do not have it, run `plan` again and show the person what would change. Nothing was changed."})
    name = PENDING_PREFIX + plan_id
    try:
        if not is_plan_folder(name): raise OSError
        with open(os.path.join(BACKUP, name, "plan.json"), encoding="utf-8") as fh: plan = json.load(fh)
        with open(os.path.join(BACKUP, name, "latest.zip"), "rb") as fh: zip_bytes = fh.read()
        if plan.get("plan_id") != plan_id or not isinstance(plan.get("files"), dict): raise ValueError
    except (OSError, ValueError, AttributeError):
        out({"ok": False, "error": "There is no kept plan with that id. `apply` only installs what `plan` looked at." + again})
    if time.time() - float(plan.get("planned_at") or 0) > PLAN_GOOD_FOR_HOURS * 3600:
        out({"ok": False, "error": "The plan is more than a day old." + again})
    if hashlib.sha256(zip_bytes).hexdigest() != plan.get("archive_sha256"):
        out({"ok": False, "error": "The kept download is not the one the plan looked at." + again})
    return zip_bytes, plan


def cmd_apply():
    plan_id = sys.argv[2] if len(sys.argv) > 2 else ""
    zip_bytes, plan = pending_plan(plan_id)
    with tempfile.TemporaryDirectory() as tmp:
        latest, commit = unpack(zip_bytes, tmp)
        if read_version(latest) != plan.get("version") or commit != plan.get("commit"):
            out({"ok": False, "error": "The kept download does not match the plan. Run `plan` again. Nothing was changed."})
        new, changed, maps = diff(latest)
        # The yes covered the plan's list. If a file on it was edited since, or the list would now be
        # different (a skill the person changed after the plan), stop: that file was never agreed to.
        planned, now = plan["files"], state_of(new, changed)
        if now != planned:
            differs = sorted(rel for rel in set(now) | set(planned) if now.get(rel) != planned.get(rel))
            out({"ok": False, "files_that_differ": differs,
                 "error": "Stopped before changing anything: these files changed after the plan was made, so the plan the person "
                          "said yes to no longer matches this folder. Run `plan` again, show the person what would change now, and ask again."})
        folders = [f for f in new_folders(latest) if f in (plan.get("new_folders") or [])]
        # Every place is checked before anything is written.
        places = check_places(new, changed, folders)
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
        was = local_version()
        backup = os.path.join(BACKUP, f"{was}-{stamp}")
        if os.path.islink(backup):
            out({"ok": False, "error": "Stopped before changing anything: the backup folder for this update is a link. Remove it and run `apply` again."})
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
            if inside_root(rel) != dst:           # looked at again now that its folder exists
                out({"ok": False, "file": rel, "error": "Stopped: a file's place changed while the update ran. Files before this one were updated; "
                                                        "their old versions are in the backup. Run `plan` again."})
            # Written beside the file first, under a name made new for this write, then swapped in, so a copy
            # that stops half way leaves the old file whole and a file already there is never written through.
            fd, part = tempfile.mkstemp(prefix=".noeai-new-", dir=os.path.dirname(dst))
            try:
                with os.fdopen(fd, "wb") as fh, open(os.path.join(latest, rel), "rb") as src: shutil.copyfileobj(src, fh)
                shutil.copystat(os.path.join(latest, rel), part)
                os.replace(part, dst)
            except BaseException:
                try: os.unlink(part)
                except OSError: pass
                raise
        made = []
        for rel in folders:
            os.makedirs(os.path.join(ROOT, rel), exist_ok=True); made.append(rel)
        for pid in kept_plans(): clear_plan(PENDING_PREFIX + pid)   # every kept plan is out of date now
        out({"ok": True, "was_on": was, "now_on": local_version(), "commit": commit, "added": new, "replaced": changed,
             "folders_made": made, "backup": os.path.relpath(backup, ROOT) if (changed or maps) else None,
             "map_files_left_alone": maps,
             "newer_map_files_kept_in": os.path.relpath(os.path.join(backup, "newer-map-files"), ROOT) if maps else None,
             "map_files_note": MAPS_NOTE if maps else None})


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    {"check": cmd_check, "plan": cmd_plan, "apply": cmd_apply}.get(cmd, cmd_check)()
