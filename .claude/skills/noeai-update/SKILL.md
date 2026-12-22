---
name: noeai-update
description: Checks whether a newer version of the NoeAI Content and Ads OS is out, tells the person in plain words what is new and what it would change for them, and changes nothing until they say yes. Use when the person says "check for updates", "update my OS", "Noe pushed an update", "is there a new version", or asks what changed.
---

# NoeAI update

New versions of this system come out as it improves: new agents, new skills, fixes. This skill finds out what is new and tells the person what it means **for them**. It does not change anything until they say yes.

**Words used here.** The *system files* are the parts that came with the download and that the person does not fill in: the skills, the agents, the app pages, the routines and the loose files at the top of the folder. *Their files* are everything they made: their guides and voice in `reference/`, and everything inside `content/`, `ads/` and `funnels/`. A *map file* is a `CONTEXT.md`: the short page in a folder that tells an agent what is in it. The map files inside `content/`, `ads/` and `funnels/` count as theirs, because they sit in their folders.

## The one rule

**Their files are never touched.** Not their guides, not their voice, not `reference/config.md`, not a single video, ad or flow, and not a map file inside `content/`, `ads/` or `funnels/`. An update only ever adds or replaces system files, and only after a yes. The script refuses to write any file inside those four folders; the one thing it adds there is a new, empty folder. *Why: an update that eats someone's customer guide is worse than no update.*

## Step 1: Check

Run:

```
python3 .claude/skills/noeai-update/scripts/update.py check
```

It reads the version in this folder and the latest one online, and returns what changed in between. It downloads nothing else and changes nothing.

- **Already up to date:** say so in one line and stop. "You are on the latest version (0.7.0). Nothing to do."
- **It cannot get online:** say that, and that nothing was changed.
- **Python is missing:** read `VERSION` in this folder, open https://github.com/noe-varner/noeai-content-ads-os/blob/main/CHANGELOG.md, and do steps 2 and 3 by reading. Skip step 4 and tell them how to update by hand (bottom of this file).

## Step 2: Say what is new, in plain words

List each change as one short line a non-technical person understands. Newest first. No file names, no version-by-version dump: group them.

> **What's new since your version (0.5.1 → 0.7.0)**
> - A Guides tab in Notion with your customer guide and offer guide
> - Setup now connects Notion before it asks about your business
> - A way to check for updates (this)

## Step 3: Say what it would change for this person

This is the part that matters. Read their workspace before you answer: `reference/config.md` (what is linked, which apps are connected, whether the team started), which agents exist in `.claude/agents/`, and their Notion if it is linked. Then sort every change into one of these:

| Kind | What you tell them |
|---|---|
| **Works as soon as they update** (a new or better skill, a fix) | what they can now do, in one line, with the words they would type |
| **A new agent** | its name and job, and that you can start it once they update |
| **Something new in the Notion template** (a new list, tab or field) | their copy of the template does not get it by itself. Say whether you can add it to their Notion for them (a list or field: yes, with their yes) or whether they would need to duplicate the template again (example rows, views) |
| **A change to setup** | it only matters for a new person. If their setup is done, say "nothing for you to do" |
| **Does not apply to them** (an ads fix and they do not run ads; an app they have not connected) | say it is there when they get to it |

Then run the plan, so you can tell them exactly what an update would touch:

```
python3 .claude/skills/noeai-update/scripts/update.py plan
```

It downloads the latest version once, compares, and keeps that download in `.noeai-backup/pending-<plan id>/` for step 4. It returns a `plan_id`, the system files that are new, the ones that would be replaced, and any new empty folders. It changes nothing of theirs. Keep the `plan_id`: it names the plan you are about to show them, and step 4 needs it.

**If the plan stops and names a link:** a system file, a folder on its path, or `.noeai-backup` is a link to somewhere else (a shortcut that points at another file or folder). The update never writes or deletes through a link. Tell the person which one, in plain words, and let them decide what to do with it. Do not remove it for them without a yes.

**If the plan lists `map_files_left_alone`:** the latest version has a newer map file for one of their own folders. The update will not replace it. Tell them in one line, for example: "There is a newer map for your content folder. I leave yours as it is; the new one will be kept beside the backup if you want to see it." Never copy it in yourself. *Why: it sits in their folder, and they may have changed it.*

Tell them, in words: how many things would be added, how many replaced, and "your guides, your voice, your videos, your ads and your settings are not touched". Do not list file paths unless they ask.

**If they changed a system file themselves** (they edited a skill or an agent), the plan shows it as one that would be replaced. You cannot tell their edit from an old version, so say: "If you changed any of your skills or agents yourself, tell me which, and I will leave those alone." Leave those out in step 4.

## Step 4: Only on a yes

Ask once: "Want me to bring you up to date? It adds the new parts and replaces the old system files. A copy of every replaced file is kept first."

On a yes:

```
python3 .claude/skills/noeai-update/scripts/update.py apply <plan_id>
```

Use the `plan_id` of the plan you showed them, not a later one.

It installs the same download the plan looked at, so they get exactly what they said yes to, even if a newer version came out in the meantime. It copies every file it is about to replace into `.noeai-backup/<old version>-<date>/`, then adds and replaces system files only. Read the result back to them in one or two lines. If it lists `map_files_left_alone`, say where the newer copies are (`newer_map_files_kept_in`) and that theirs were not changed.

If it stops and asks for a new plan (no kept plan with that id, the plan is more than a day old, or files changed after the plan was made): run the plan again, tell them what it shows now, and ask again. When it lists `files_that_differ`, name those to the person: one of them was edited after they said yes. *Why: a yes covers the plan they were shown, not a later one.*

If they named files to leave alone, do not run `apply`. Copy the other files across yourself from the plan's list, one by one, backing each up first.

Then finish the parts the script cannot do, each with its own yes:

1. **New agent:** start its session, named as "Session names" in `.claude/agents/content-agent.md` says.
2. **New Notion list or field:** add it to their copy, and save any new id in `reference/config.md` under Notion. Adding a line to `reference/config.md` for something new is fine; never change a line they filled in.
3. **Agents already running** still hold their old instructions. Tell each one: "Read your agent file and your skill again." If the app cannot message them, tell the person to close and reopen those sessions.

Close with what they can do now that they could not before, in one line.

## You never

- Change, move or delete anything in `reference/`, `content/`, `ads/` or `funnels/` (other than adding a new empty folder or a new line in `reference/config.md`). That includes the map files (`CONTEXT.md`) inside them: report a newer one, never copy it in.
- Update without a yes, or on a schedule.
- Delete a skill or agent the person has, even if the latest version no longer has it. Say it was retired and what replaced it, and let them choose.
- Remove the backup folder. Tell them it is there; it is theirs to delete.

## Updating by hand

If nothing can run on their computer: download the ZIP from https://github.com/noe-varner/noeai-content-ads-os, unzip it somewhere else (not over this folder), and copy across only these: the `.claude` folder, `apps`, `routines`, and the loose files at the top (`CLAUDE.md`, `AGENTS.md`, `README.md`, `CHANGELOG.md`, `START-HERE.md`, `VERSION`). Leave `reference`, `content`, `ads` and `funnels` alone.
