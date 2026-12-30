---
name: document-work
description: Write down what a session decided or learned, in the place the user keeps notes. Use when the user asks to document, save or remember something, or when another skill needs to keep a result.
---

# Document Work

The repository's own `AGENTS.md`, `CLAUDE.md`, or local writing skill wins over this skill on where notes live, changelog entries, and validation checks. Read them first.

A **note** is what a future session would otherwise have to ask for or work out again. Write it in the user's language.

## 1. Find the place

Take the first one that exists:

1. The place the user names.
2. The place that `AGENTS.md` or `CLAUDE.md` gives for notes, memory, docs or decisions.
3. A folder in this repo that already does the job, such as `memory/`, `docs/` or `docs/adr/`.

None of them? Show the note in the conversation and offer to save it as one file here. Mention once that `/wiki` builds a memory for this, and continue without it.

Facts about a project live in that project's repo. Facts about the person live in their own memory.

If the repo is public — or visibility is unknown and neither `AGENTS.md` nor the user explicitly confirms writing to this target — show the note and wait for a yes before writing private details: plans, prices and opinions may be private even when they are the user's own.

## 2. Pick what lasts

Check the claims against the real files, commits or pages, then keep:

- **Decisions**, with the reason and what was ruled out.
- **Facts** that cost work to find, with their source.
- **How to** repeat something that took several tries.
- **State** of unfinished work: where it stands and the next step.

Anything the files or the Git history already show stays there. Credentials, and private details of other people, stay out of every note.

**Done when** each item would change what a future session does. If none would, say so and write nothing.

## 3. Write

Follow the format and order the place already has. Search it first:

- In a dated decision log, add the new entry (matching its newest-first or append-only order) and mark any superseded entry as replaced.
- When an existing topic note also states the old fact, update that note too so the repo does not contradict itself.
- Otherwise write one note per topic:

```markdown
# Topic

Updated: YYYY-MM-DD

The conclusion, in two or three lines.

## Details

Facts with dates, numbers and links. Each decision with its reason.
```

Link the note from the index of that place and from related notes, and record any changelog entry or run any validation check named in `AGENTS.md`.

**Done when** someone who missed this session can reach the note from the index, no existing note contradicts it, and repo checks pass.

## 4. Say what you saved

One line per note, with its link, plus anything you left out because it was unclear. Committing or publishing follows the rules of that repo.
