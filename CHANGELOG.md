# Changelog

## 0.2.0 (2026-12-18)

One folder, one command.

- The folder you download is now your workspace. There is no second folder.
- `/noeai-setup` starts your team of seven first, then builds your customer guide and offer guide from documents you drop in or from your answers.
- `apps/` has one ready file per app. In each lesson you type "connect" and the app's name.
- `routines/` holds the two data routines. Type "set up my data" and the blanks are filled in for you.

## 0.1.2 (2026-12-17)

Fixes from the first test inside the Claude desktop app, where all seven teammates started and Notion linked.

- "link my Notion" now has its own steps in the Content Agent's file, and finds the database before the lists so it cannot pick up a different database with the same name.
- Starting the team handles apps that only open five sessions at a time, and tells you what the idle teammates in your sidebar mean.
- One name for things: a database with four lists.

## 0.1.1 (2026-12-17)

Fixes from the first clean-folder test.

- Setup no longer tries to start the team from the installer folder. You open your new folder and type "start my team".
- Setup works without Notion. Link it later with "link my Notion".
- The setup questions and your reference files now match.
- Scripter: works in a set-up workspace with no card, asks for the on-screen words when you paste a transcript, and always ends with three hooks.

## 0.1.0 (2026-12-17)

First version.

- Setup skill that builds your workspace and starts the team.
- Content Agent plus seven teammates: Researcher, Ideator, Scripter, Editor, Poster, Trial Reels, DM Flow.
- Seven skills, one per teammate, and two scheduled routines for your content data and competitor outliers.
- Notion as the one place your content and ads live.

Not in this version: the ads team, and automatic app connections.
