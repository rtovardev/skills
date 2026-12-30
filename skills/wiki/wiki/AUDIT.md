# Wiki Audit & Tend Procedure

Use this checklist when running `/wiki` in **Adopt & tend** mode (either an existing notes folder or an active personal wiki). Everything before **Apply** is read-only.

## 1. Measure

- Read `AGENTS.md` (or `CLAUDE.md`) and the memory index it points to (typically `memory/index.md`) if present, and follow the rules they set.
- Note any dirty or untracked files from `git status --short` up front so work in progress is never proposed for deletion.
- Count pages and words per folder, plus the words loaded on every session start.
- Use Git to see what changed since the last audit commit (such as `tend:` or the last wiki-cleanup commit). On a first run, read everything — dispatch one subagent with a fresh context per folder when it does not fit in one reading.

## 2. Find the problems

| Problem | Check |
|---|---|
| **Stale** | Says "now" or "pending" about something finished; a date passed; a path, link, or tool is gone |
| **Contradiction** | Two pages, or a page and `AGENTS.md`, say different things |
| **Duplicate** | The same fact lives in two places |
| **Orphan** | The index does not reach the page |
| **Dead weight** | Nobody would miss it: logs, copies, retired work, generated files, what Git already keeps |
| **Heavy start** | `AGENTS.md` or the index holds detail that belongs in a page |
| **Structure** | Missing context file or memory index, mixed session rules and detail notes, or missing secret protection in `.gitignore` |
| **Exposed** | Private data of other people, and any credential files reported in step 1 |

Check each claim against the real file, link, or repo. When two pages disagree, the newest one with a source wins; without a source, put it to the user as a decision.

**Done when** every page in scope was checked and every finding has its path and evidence.

## 3. Propose

Show clearly:

- Size before and after (pages, words, and session-start words).
- Numbered changes in this order: **delete, merge, update, move, link, improve**.
- Mark each item **safe** (a verifiable fact) or **decision** (only the user knows), with your recommendation for each decision.
- For existing non-wiki folders, propose targeted structural improvements (such as adding `AGENTS.md`, `CLAUDE.md`, `memory/index.md`, or `.gitignore` rules) without forcing a rewrite or overwriting existing files. If no skills are configured yet, offer step **4A** from [SKILL.md](SKILL.md) as a decision item.
- Give an honest verdict: is this wiki the right size and structure for how it is used?

**Stop here until the user approves**, by number or all safe items at once.

## 4. Apply

Start from a clean Git state.

- Delete approved files instead of archiving them when Git already tracks them. Check each with `git ls-files`: if a file is ignored, untracked, or outside Git, warn that deletion is permanent and get a separate yes.
- Fix every link to moved or merged pages.
- Verify every page is reachable from the index and every link opens.
- Commit following the repo's commit convention (or as `tend: <what changed>` when the repo sets none), and close with the new size and any questions still open.

**Done when** every approved number is applied or explained.
