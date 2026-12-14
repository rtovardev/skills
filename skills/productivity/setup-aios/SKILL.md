---
name: setup-aios
description: Set up your personal AI operating system, a folder with your context, an LLM wiki as memory, and your skills.
disable-model-invocation: true
argument-hint: "Folder to set up, or nothing for this one"
---

# Set Up Your AIOS

An **AIOS** is one folder of plain text with three layers: context (`AGENTS.md`), memory (`memory/`) and skills. Any coding agent opened inside it already knows the person. Write everything in the user's language, headings and templates included; `AGENTS.md`, `CLAUDE.md`, `memory/`, `sources/` and `index.md` keep their names.

## 1. Look

Read what the folder has: `AGENTS.md`, `CLAUDE.md`, notes, skills, Git. Then pick the case:

- **Empty folder**: build everything.
- **Folder in use**: every file that exists stays as it is. Create the missing files, and show each line you want to add to an existing one before adding it.
- **Code project**: an AIOS is about a person, so offer a new folder beside it.

Tell the user in three lines what you found, what you will build, and that you will ask up to seven questions.

## 2. Interview

One question per message. Skip what the files already answer; ask once more when an answer is too vague to act on.

1. What is your name, and what do you do?
2. What are you working on now?
3. Which areas do you want in here? Examples: work, studies, clients, content.
4. How do you want me to answer and work?
5. What must I never do without asking?
6. Which task do you repeat every week and want to hand over?
7. Where does your information live today? Examples: calendar, email, Drive, Notion.

**Done when** each question has an answer or the user passed on it. A passed question stays out of the files.

## 3. Build

Show the folder tree you are about to write, marking what is new and what you would edit, and wait for a yes. In a folder in use, each step below applies only to what is missing. Then:

1. Write `AGENTS.md` from [templates/AGENTS.md](templates/AGENTS.md), with their words and without placeholders or empty sections. Keep it under one screen: it loads in every session.
2. Write `CLAUDE.md` with the single line `@AGENTS.md`.
3. Write `memory/index.md` from [templates/index.md](templates/index.md), and the first page, `memory/profile.md`, with goals and answers 6 and 7.
4. Create `sources/` and one folder per area from answer 3, named as the user calls it. Give each a one-line `README.md` that says what goes there, so Git keeps it.
5. Run `git init` if there is no repo, and make sure `.gitignore` covers `.env*` and keys. Commit only the files you wrote; work that was already pending stays out of it.

Offer a backup on GitHub. The repo is **private**, and it is created only after a yes.

**Done when** every file you linked exists and no placeholder is left.

## 4. Prove it

Ask a subagent with a fresh context, or the user in a new session, to open the folder and answer: "Who am I, and what am I working on?" Fix `AGENTS.md` until the answer comes from the files.

## 5. Hand it over

Say in a few lines what was built, then give the next step that fits:

- **Use it today**: put real material in `sources/` and ask for something about it.
- **Remember**: say "document this" when something is worth keeping (`document-work`).
- **The weekly task** from answer 6: offer to write it as their first skill, in `.agents/skills/`. Claude Code reads `.claude/skills/`, so link that folder to it.
- **Apps** from answer 7: connect one, with the connector the agent already offers, and test it with a read. Keys go in the connector or an environment variable.
- **Once a month**: `/tend-aios` for the memory and `/tend-skills` for the skills.

Name any of those skills that is missing and give the command: `npx skills@latest add rtovardev/skills`.
