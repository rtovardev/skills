---
name: setup-wiki
description: Set up your personal wiki — a folder with your context, an LLM wiki as memory, and your skills — or audit and improve an existing system.
disable-model-invocation: true
argument-hint: "Folder to set up or improve, or nothing for this one"
---

# Set Up Your Personal Wiki

A **personal wiki** is one folder of plain text with three layers: context (`AGENTS.md`), memory (`memory/`) and skills. Any coding agent opened inside it already knows the person. Write everything in the user's language, headings and templates included; `AGENTS.md`, `CLAUDE.md`, `memory/`, `sources/` and `index.md` keep their names.

## 1. Look

Read what the folder already has: `AGENTS.md`, `CLAUDE.md`, notes, wiki or memory folders, skills, `.gitignore`, Git. Then pick the case:

- **Empty folder**: build everything from scratch.
- **Existing system or folder in use**: audit what is already there first. Every file that exists stays as it is. Identify concrete gaps or improvements over their current setup — for example, a missing context file or memory index, an `AGENTS.md` that is too heavy for every session, unindexed notes, missing `.gitignore` rules for secrets, or no skills folder. Propose only the improvements that add value, and show each line you want to add or change before touching an existing file.
- **Code project**: a personal wiki is about a person, so offer a new folder beside it.

Tell the user in three lines what you found, what you will build or improve, and how many questions you will ask (up to seven from scratch; only what is missing for an existing system).

## 2. Interview

One question per message. Skip what the existing files already answer; ask once more when an answer is too vague to act on.

1. What is your name, and what do you do?
2. What are you working on now?
3. Which areas do you want in here? Examples: work, studies, clients, content.
4. How do you want me to answer and work?
5. What must I never do without asking?
6. Which task do you repeat every week and want to hand over?
7. Where does your information live today? Examples: calendar, email, Drive, Notion.

**Done when** each remaining question has an answer or the user passed on it. A passed question stays out of the files.

## 3. Build or improve

Show the folder tree or change list you are about to apply, marking what is new and what you would edit, and wait for a yes. In an existing system, apply only the approved improvements and never overwrite prior work. Then:

1. Write or refine `AGENTS.md` from [templates/AGENTS.md](templates/AGENTS.md), with their words and without placeholders or empty sections. Keep it under one screen: it loads in every session.
2. Write `CLAUDE.md` with the single line `@AGENTS.md` (if missing).
3. Write `memory/index.md` from [templates/index.md](templates/index.md) (or link existing notes into an index), and create `memory/profile.md` with goals and answers 6 and 7 when not already documented.
4. Create `sources/` and one folder per area from answer 3 that does not exist yet, named as the user calls it. Give each new folder a one-line `README.md` that says what goes there, so Git keeps it.
5. Run `git init` if there is no repo, and make sure `.gitignore` covers `.env*` and keys. Commit only the files you wrote; work that was already pending stays out of it.

Offer a backup on GitHub if there is no remote yet. The repo is **private**, and it is created only after a yes.

**Done when** every file you linked exists and no placeholder is left.

## 4. Prove it

Ask a subagent with a fresh context, or the user in a new session, to open the folder and answer: "Who am I, and what am I working on?" Fix `AGENTS.md` until the answer comes from the files.

## 5. Hand it over

Say in a few lines what was built or improved, then give the next step that fits:

- **Use it today**: put real material in `sources/` and ask for something about it.
- **Remember**: say "document this" when something is worth keeping (`document-work`).
- **The weekly task** from answer 6: offer to write it as their first skill, in `.agents/skills/`. Claude Code reads `.claude/skills/`, so link that folder to it.
- **Apps** from answer 7: the user connects them, one at a time and read-only first, with the connector their agent already offers. Keys stay in the connector.
- **Once a month**: `/tend-wiki` for the memory and `/tend-skills` for the skills.

If one of those skills is missing, say which; the README of this set explains how to install it.
