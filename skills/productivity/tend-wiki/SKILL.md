---
name: tend-wiki
description: Audit and tend your personal wiki or existing notes system, fix what is stale, duplicated or lost, and propose concrete improvements.
disable-model-invocation: true
argument-hint: "Folder to review, or nothing for this one"
---

# Tend Your Personal Wiki

Memory grows on its own; it stays useful only when someone **prunes** it. This review covers your context and memory — whether it was built with `/setup-wiki` or is an existing notes or wiki folder you already maintain. Skills have their own: `/tend-skills`.

Everything before step 4 is read-only.

## 1. Measure

Search first for credentials by pattern (keys, tokens, passwords), printing file names only (`grep -rlE`). Leave those files out of every reading and report them right away by path: the user has to revoke the credential, because Git still holds it after the file is gone.

Read `AGENTS.md` (or `CLAUDE.md`) and the memory index if present, and work from the rules they set. If the folder already has notes or context files but does not follow the `/setup-wiki` layout yet, audit it as it is and include concrete structural improvements in step 3. Only if the folder has neither context nor notes yet, point to `/setup-wiki` and stop.

Count pages and words per folder, and the words that load in every session. Use Git to see what changed since the last review (the last commit that starts with `tend:`); on a first run, read everything, with one subagent per folder when it does not fit in one reading.

## 2. Find the problems

| Problem | Check |
|---|---|
| **Stale** | It says "now" or "pending" about something finished; a date passed; a path, link or tool is gone |
| **Contradiction** | Two pages, or a page and `AGENTS.md`, say different things |
| **Duplicate** | The same fact lives in two places |
| **Orphan** | The index does not reach the page |
| **Dead weight** | Nobody would miss it: logs, copies, retired work, generated files, what Git already keeps |
| **Heavy start** | `AGENTS.md` or the index holds detail that belongs in a page |
| **Structure** | In an existing or grown system: missing index, mixed session rules and detail notes, or missing secret protection in `.gitignore` |
| **Exposed** | Private data of other people, and the files step 1 reported |

Check each one against the real file, link or repo. When two pages disagree, the newest one with a source wins; without a source, it is a question for the user.

**Done when** every page was checked and every problem has its path and evidence.

## 3. Propose

Show on one screen: the size before and after, and the changes, numbered and in this order: delete, merge, update, move, link, improve. Mark each one **safe** (a fact anyone can check) or **decision** (only the user knows). For existing systems, propose concrete improvements tailored to how the user already works rather than forcing a rewrite. Give your recommendation for each decision, and your honest verdict: is this wiki the right size and structure for how it is used?

**Stop here until the user approves**, by number or all the safe ones at once.

## 4. Apply

Start from a clean Git state. Delete what is approved instead of archiving it, since Git keeps the history. That holds only for committed files: check each one with `git ls-files`, and when a file is ignored, untracked or outside Git, say that deleting it is permanent and get a separate yes. Fix every link to what moved.

Check that every page is reachable from the index and every link opens. Then commit as `tend: <what changed>`, following the rules of that repo, and close with the new size and the questions that are still open.

**Done when** every approved number is applied or explained.
