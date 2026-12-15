---
name: wiki
description: Set up a personal wiki from scratch, adopt an existing notes folder, or audit and tend an active wiki to prune what is stale, duplicated, or lost.
disable-model-invocation: true
argument-hint: "Folder to set up, adopt, or tend, or nothing for this one"
---

# Personal Wiki

A **personal wiki** is one folder of plain text with three layers: context (`AGENTS.md`), memory (`memory/`), and skills. Any agent opened inside it already knows the person. Write everything in the user's language, headings and templates included; `AGENTS.md`, `CLAUDE.md`, `memory/`, `sources/`, and `index.md` keep their names.

Everything before the approved write step is read-only.

## 1. Inspect the folder

First scan for exposed credentials by pattern (keys, tokens, passwords), printing file names only (`grep -rlE`). Leave those files out of every reading and report them right away by path: the user must revoke them, because Git still holds them after deletion.

Then inspect `AGENTS.md`, `CLAUDE.md`, notes/memory folders, skills, `.gitignore`, and Git history, and pick the mode:

- **Empty folder** → follow **Set up**.
- **Existing notes or context folder without a wiki layout** → follow **Adopt & tend** (read [AUDIT.md](AUDIT.md)).
- **Active personal wiki** → follow **Adopt & tend** (read [AUDIT.md](AUDIT.md)).
- **Code project** → a personal wiki is about a person; offer a new folder beside it and stop until confirmed.

Tell the user in three lines what you found, which mode applies, and what happens next.

## Mode A: Set up (from scratch)

### 2A. Interview

Ask in one numbered round (or one at a time if the user prefers), skipping anything already clear:

1. What is your name, and what do you do?
2. What are you working on now?
3. Which areas do you want in here? Examples: work, studies, clients, content.
4. How do you want me to answer and work?
5. What must I never do without asking?
6. Which task do you repeat every week and want to hand over?
7. Where does your information live today? Examples: calendar, email, Drive, Notion.

Passed questions stay out of the files.

### 3A. Build

Show the folder tree you will create and wait for a yes. Then:

1. Write `AGENTS.md` from [templates/AGENTS.md](templates/AGENTS.md) in their words, with no placeholders or empty sections. Keep it under one screen: it loads in every session.
2. Write `CLAUDE.md` with the single line `@AGENTS.md`.
3. Write `memory/index.md` from [templates/index.md](templates/index.md) and `memory/profile.md` with goals, weekly tasks, and tools.
4. Create `sources/` and one folder per area from answer 3, each with a one-line `README.md` so Git tracks it.
5. Run `git init` if needed, ensure `.gitignore` covers `.env*` and keys, and commit only the files you wrote. Offer a **private** GitHub backup only after a yes.

### 4A. Prove it and hand over

Ask a subagent with a fresh context to open the folder and answer: *"Who am I, and what am I working on?"* Fix `AGENTS.md` until the answer comes from the files.

Close with what was built and concrete next steps: drop real material in `sources/`, use `document-work` to save what lasts, turn the weekly task into a skill in `.agents/skills/` (linked from `.claude/skills/` if using Claude Code), connect apps read-only first, and run `/wiki` monthly to prune it.

## Mode B: Adopt & tend (existing folder or active wiki)

Follow [AUDIT.md](AUDIT.md):

1. **Measure**: count pages, words per folder, and words loaded every session; use Git since the last `tend:` commit (or read everything on a first run, using subagents per folder when large).
2. **Find problems**: check every page against real files and links for stale info, contradictions, duplicates, orphans, dead weight, heavy start, structural gaps, and exposed data.
3. **Propose**: show size before/after and numbered changes (`delete`, `merge`, `update`, `move`, `link`, `improve`), each marked **safe** or **decision** with your recommendation, plus an honest verdict on size and structure. **Stop until approved.**
4. **Apply**: from a clean Git state, apply only approved numbers, fix all links, verify every page is reachable from the index, and commit as `tend: <what changed>`. Never overwrite prior work without approval.
