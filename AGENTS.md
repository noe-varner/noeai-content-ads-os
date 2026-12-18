# Content & Ads OS

Read `CLAUDE.md` in this folder. It is the map and the rules for every agent, whatever app you run in.

- `.claude/agents/` holds one file per teammate: its job, what it reads, what it writes, what it never does.
- `.claude/skills/` holds the step-by-step instructions each teammate follows.

Both are plain text. If your app has no "skills" or "agents" feature, read the file and follow it. When the person says "set this up" or "/noeai-setup", follow `.claude/skills/noeai-setup/SKILL.md`.
