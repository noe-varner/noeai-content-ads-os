#!/usr/bin/env python3
"""
kie_image.py: make images on KIE.ai. Standard library only.

KIE.ai runs many image models behind one address. This script sends a prompt,
waits for the pictures, and saves them in a folder.

Commands
    check       Is a key saved, and does KIE accept it? Spends nothing.
    save-key    Opens a small window where the person pastes their KIE key.
                The key goes into the computer's own password store (Mac) or a
                private file in the home folder. It is never printed.
    make        Make images.

    python3 kie_image.py make --prompt-file prompt.txt --count 3 \
        --aspect 4:5 --name problem-fix --out ads/2-creative/2026-01-05-problem-fix/drafts

    Add --ref <file or link> (repeatable) to edit or build on existing images.
    Add --model <name> to use another model.

Where the key is looked for, in order
    1. the KIE_API_KEY environment variable
    2. the Mac password store (Keychain), under the name "kie-api-key"
    3. a file in the home folder: ~/.noeai-tools/kie-key.txt

Every run ends with one line starting RESULT= followed by JSON.
"""

import argparse
import json
import mimetypes
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime
from pathlib import Path

API = "https://api.kie.ai/api/v1"
UPLOAD = "https://kieai.redpandaai.co/api/file-stream-upload"
KEYCHAIN_NAME = "kie-api-key"
KEY_FILE = Path.home() / ".noeai-tools" / "kie-key.txt"

# Short names for the models this skill was tested with. Any other name is sent
# to KIE as written, so the person can use any model KIE offers.
#   text  = the model's name on KIE when no reference image is given
#   edit  = its name when reference images are given (None = it takes none)
#   refs  = the field that model expects reference image links under
MODELS = {
    "gpt-image-2": {
        "text": "gpt-image-2-text-to-image",
        "edit": "gpt-image-2-image-to-image",
        "refs": "input_urls",
        "extra": {},
    },
    "nano-banana-pro": {
        "text": "nano-banana-pro",
        "edit": "nano-banana-pro",
        "refs": "image_input",
        "extra": {"resolution": "2K", "output_format": "png"},
    },
}
DEFAULT_MODEL = "gpt-image-2"


def finish(result, code=0):
    print("RESULT=" + json.dumps(result))
    sys.exit(code)


# ---------- the key ----------

def find_key():
    """Return (key, where). Never print the key."""
    key = os.environ.get("KIE_API_KEY", "").strip()
    if key:
        return key, "environment"
    if sys.platform == "darwin":
        try:
            r = subprocess.run(
                ["security", "find-generic-password", "-s", KEYCHAIN_NAME, "-w"],
                capture_output=True, text=True, timeout=15,
            )
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip(), "keychain"
        except Exception:
            pass
    if KEY_FILE.exists():
        key = KEY_FILE.read_text().strip()
        if key:
            return key, "home-folder file"
    return "", ""


def ask_for_key():
    """Open a window on the person's screen. Returns the pasted key, or ''."""
    if sys.platform == "darwin":
        script = (
            'display dialog "Paste your KIE.ai API key. It is saved in your Mac\'s '
            'password store and is not shown to your AI." default answer "" '
            'with hidden answer with title "KIE.ai key" buttons {"Cancel", "Save"} '
            'default button "Save"'
        )
        r = subprocess.run(["osascript", "-e", script, "-e", "text returned of result"],
                           capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else ""
    try:
        import tkinter
        from tkinter import simpledialog
        root = tkinter.Tk()
        root.withdraw()
        key = simpledialog.askstring("KIE.ai key", "Paste your KIE.ai API key:", show="*")
        root.destroy()
        return (key or "").strip()
    except Exception:
        return ""


def cmd_save_key(_args):
    key = ask_for_key()
    if not key:
        finish({"ok": False, "error": "no_key_entered",
                "say": "No key was saved. Either the window was closed, or this computer "
                       "cannot show it. The by-hand steps are in apps/kie.md."}, 1)
    if sys.platform == "darwin":
        r = subprocess.run(
            ["security", "add-generic-password", "-U", "-a", os.environ.get("USER", "kie"),
             "-s", KEYCHAIN_NAME, "-w", key],
            capture_output=True, text=True,
        )
        if r.returncode == 0:
            finish({"ok": True, "saved_in": "keychain"})
    KEY_FILE.parent.mkdir(parents=True, exist_ok=True)
    KEY_FILE.write_text(key + "\n")
    try:
        os.chmod(KEY_FILE, 0o600)
    except OSError:
        pass
    finish({"ok": True, "saved_in": "home-folder file"})


# ---------- talking to KIE ----------

def call(method, url, key, payload=None, timeout=30):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Authorization": "Bearer " + key}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def credits_left(key):
    """Return (number or None, problem or ''). Reading the balance spends nothing."""
    try:
        body = call("GET", API + "/chat/credit", key)
    except urllib.error.HTTPError as e:
        return None, "key_rejected" if e.code in (401, 403) else "http_%s" % e.code
    except Exception:
        return None, "not_reachable"
    if body.get("code") in (401, 403):
        return None, "key_rejected"
    value = body.get("data")
    return (value, "") if isinstance(value, (int, float)) else (None, "balance_not_returned")


def cmd_check(_args):
    key, where = find_key()
    if not key:
        finish({"ok": False, "key_found": False,
                "say": "No KIE key is saved on this computer yet."})
    credits, problem = credits_left(key)
    finish({"ok": problem in ("", "balance_not_returned"), "key_found": True,
            "key_from": where, "credits": credits, "problem": problem})


def upload(path, key):
    """Send a local picture to KIE and return the link KIE gives it."""
    p = Path(path).expanduser()
    if not p.exists():
        return ""
    boundary = "----kie" + uuid.uuid4().hex
    kind = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    parts = [
        ("--%s\r\nContent-Disposition: form-data; name=\"uploadPath\"\r\n\r\nad-creator\r\n"
         % boundary).encode(),
        ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
         "Content-Type: %s\r\n\r\n" % (boundary, p.name.replace('"', ""), kind)).encode(),
        p.read_bytes(),
        ("\r\n--%s--\r\n" % boundary).encode(),
    ]
    req = urllib.request.Request(
        UPLOAD, data=b"".join(parts), method="POST",
        headers={"Authorization": "Bearer " + key,
                 "Content-Type": "multipart/form-data; boundary=" + boundary},
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read()).get("data") or {}
    except Exception:
        return ""
    return data.get("fileUrl") or data.get("downloadUrl") or ""


def wait_for(task_id, key, max_wait):
    """Wait until the task is done. Returns (links, problem)."""
    start = time.time()
    while time.time() - start < max_wait:
        try:
            data = call("GET", "%s/jobs/recordInfo?taskId=%s" % (API, task_id), key).get("data") or {}
        except Exception:
            time.sleep(5)
            continue
        state = str(data.get("state", "")).upper()
        if state == "SUCCESS":
            result = data.get("resultJson") or {}
            if isinstance(result, str):
                try:
                    result = json.loads(result)
                except ValueError:
                    result = {}
            links = result.get("resultUrls") or result.get("result_urls") or []
            if not links:
                for value in result.values():
                    if isinstance(value, list) and value:
                        links = value
                        break
            return links, "" if links else "no_image_returned"
        if "FAIL" in state or "ERROR" in state:
            return [], str(data.get("failMsg") or state)[:200]
        time.sleep(4)
    return [], "timed_out"


def download(link, path):
    # KIE's result links refuse a request that has no User-Agent.
    try:
        req = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            Path(path).write_bytes(resp.read())
        return True
    except Exception:
        return False


def cmd_make(args):
    if args.prompt_file:
        prompt = Path(args.prompt_file).expanduser().read_text().strip()
    else:
        prompt = (args.prompt or "").strip()
    if not prompt:
        finish({"ok": False, "error": "no_prompt"}, 1)
    if not 1 <= args.count <= 10:
        finish({"ok": False, "error": "count_must_be_1_to_10"}, 1)

    key, _where = find_key()
    if not key:
        finish({"ok": False, "error": "no_key",
                "say": "No KIE key is saved on this computer. See apps/kie.md."}, 1)

    known = MODELS.get(args.model)
    refs = args.ref or []
    if known:
        slug = known["edit"] if refs else known["text"]
        refs_field = known["refs"]
        extra = dict(known["extra"])
    else:
        slug, refs_field, extra = args.model, args.refs_field, {}
    # A model given reference images under the wrong field name does not fail. It
    # quietly ignores them and returns an unrelated picture. So refuse to guess.
    if refs and not refs_field:
        finish({"ok": False, "error": "refs_field_needed",
                "say": "This model is not one the script knows. To send reference images "
                       "to it, pass --refs-field with the field name from that model's "
                       "page on KIE."}, 1)

    ref_links = []
    for r in refs:
        if r.lower().startswith(("http://", "https://")):
            ref_links.append(r)
            continue
        link = upload(r, key)
        if not link:
            finish({"ok": False, "error": "reference_upload_failed", "file": r}, 1)
        ref_links.append(link)

    body = {"prompt": prompt, "aspect_ratio": args.aspect}
    body.update(extra)
    if ref_links:
        body[refs_field] = ref_links

    before, _ = credits_left(key)
    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    tasks, problems = [], []
    for n in range(1, args.count + 1):
        try:
            reply = call("POST", API + "/jobs/createTask", key, {"model": slug, "input": body})
        except urllib.error.HTTPError as e:
            problems.append({"image": n, "problem": "http_%s" % e.code})
            if e.code in (401, 402, 403):
                break  # wrong key or no credits: the rest would fail the same way
            continue
        except Exception as e:
            problems.append({"image": n, "problem": str(e)[:120]})
            continue
        task_id = (reply.get("data") or {}).get("taskId")
        if task_id:
            tasks.append((n, task_id))
        else:
            problems.append({"image": n, "problem": str(reply.get("msg") or reply)[:200]})
            if reply.get("code") in (401, 402, 403):
                break
        time.sleep(0.5)

    stamp = datetime.now().strftime("%H%M%S")
    saved = []
    for n, task_id in tasks:
        links, problem = wait_for(task_id, key, args.max_wait)
        if problem:
            problems.append({"image": n, "problem": problem})
            continue
        for i, link in enumerate(links):
            ext = "png" if ".png" in link.lower() else "jpg"
            extra_part = "-%d" % (i + 1) if i else ""
            path = out / ("%s-%s-v%d%s.%s" % (args.name, stamp, n, extra_part, ext))
            if download(link, path):
                saved.append(str(path))
            else:
                problems.append({"image": n, "problem": "download_failed"})

    after, _ = credits_left(key)
    used = before - after if isinstance(before, (int, float)) and isinstance(after, (int, float)) else None
    finish({"ok": bool(saved), "saved": saved, "problems": problems, "model": slug,
            "used_references": len(ref_links), "credits_used": used, "credits_left": after},
           0 if saved else 1)


def main():
    ap = argparse.ArgumentParser(description="Make images on KIE.ai")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    sub.add_parser("save-key")
    mk = sub.add_parser("make")
    mk.add_argument("--prompt")
    mk.add_argument("--prompt-file", help="a text file holding the prompt")
    mk.add_argument("--model", default=DEFAULT_MODEL,
                    help="a short name (%s) or any model name from KIE" % ", ".join(MODELS))
    mk.add_argument("--ref", action="append", help="reference image: a file or a link. Repeatable")
    mk.add_argument("--refs-field", help="only for a model the script does not know")
    mk.add_argument("--aspect", default="4:5", help="1:1, 4:5, 9:16 or 16:9")
    mk.add_argument("--count", type=int, default=3)
    mk.add_argument("--name", default="ad")
    mk.add_argument("--out", required=True, help="folder to save into")
    mk.add_argument("--max-wait", type=int, default=420, help="seconds to wait per image")
    args = ap.parse_args()
    {"check": cmd_check, "save-key": cmd_save_key, "make": cmd_make}[args.command](args)


if __name__ == "__main__":
    main()
