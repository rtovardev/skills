---
name: study
description: Build and run a stateful study workspace for any topic, skill, course, or exam — with source-grounded lessons, spaced recall, practice verification, and a navigable dashboard. Use when the user wants to learn a topic systematically or prepare for an exam, midterm, certification, or interview.
---

# Study

Build and run a **study workspace** in plain files that teaches over multiple sessions. It works in two modes:

- **Open mode** (learning a concept, tool, book, or codebase): steady pace by session or daily minutes.
- **Deadline mode** (exam, midterm, final, certification, interview): prioritizes by topic weight and days left, with a day-by-day plan and a source-grounded practice test.

Write everything in the user's language.

## Learning principles

- **Ground everything in sources:** never rely on memory alone. Index every source in `RESOURCES.md` and cite only files or URLs you actually opened.
- **Storage strength over fluency:** feeling like you understood is not retention. Keep knowledge explanations clear and low-friction, then build retention through retrieval practice, spacing across sessions, and interleaving.
- **Zone of proximal development (ZPD):** challenge the learner just enough — skip what they already master and focus on the highest-leverage gap.
- **Wisdom comes from practice:** when a question requires real-world judgment, answer honestly and point to real practice or a practitioner community.

## 1. Resume or gather sources

If a study workspace already exists (`MISSION.md`, `NOTES.md`, `learning-records/`):

1. Read `MISSION.md`, `NOTES.md`, and recent `learning-records/`.
2. **Spaced recall check first:** before teaching anything new, ask 2–3 quick recall questions from prior `learning-records/`. Clarify misses, update records if needed, and then pick the next topic in the learner's ZPD (jump to step 4).

Otherwise, gather the material for this topic or exam from local files, folders, repos, or links the user shares (syllabus, slides, PDFs, notes, past exams, docs), or find high-trust primary sources when starting from scratch. Tell the user clearly if any expected source is missing or inaccessible.

**Done when** every topic has a source, and in deadline mode you have the date, format, and what the instructor or exam emphasizes.

## 2. Diagnose and map

In a single concise message, ask what only the learner knows:

- Why are you studying this, and do you have a deadline or exam format?
- Which topics do you already feel solid on, and which ones are hardest?
- How much time do you have per session or per day?
- Any instructor hints, class remarks, or real-world constraints not in the files?

From those answers, propose an adjustable roadmap in `NOTES.md` (day-by-day in deadline mode, module-by-module in open mode).

## 3. Build the study workspace

Create a dedicated folder (for example `<subject>/<topic-or-exam>/` inside the user's study or wiki directory) following [WORKSPACE-FORMAT.md](WORKSPACE-FORMAT.md): `index.html`, `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `lessons/`, `reference/`, `learning-records/`, and `assets/`.

Keep original heavy PDFs or slides where they live and reference their paths in `RESOURCES.md`; extract plain text into `sources/txt/` when needed for quick lookup. Link the folder from the subject's or wiki's index if one exists.

**Done when** every topic maps to a source in `RESOURCES.md` and a slot in `NOTES.md`.

## 4. Teach and verify

Write one short, tightly scoped interactive HTML lesson (`lessons/0001-<slug>.html`, incrementing each session) on the highest-priority weak topic in the learner's ZPD:

- **Reusable assets:** read `assets/` first; create shared CSS, quiz, or diagram helpers in `assets/` rather than duplicating code across lessons.
- **Readable and focused:** clean typography, short enough to finish in one sitting, tied to `MISSION.md`, with source citations, one primary source to read/watch, and a reminder to ask follow-up questions.
- **Unbiased interactive checks:** quiz options must be similar in length and vary the correct answer's position so formatting gives no clues.
- **Reference sheet:** when a lesson introduces reusable syntax, formulas, glossaries, or procedures, compress them into a printable sheet in `reference/`.

Add a **verification step** matched to the mode:

- **Deadline mode:** build a **practice test** in the real exam format where every question comes from the sources and every answer cites its source. Solve it yourself from the sources first and flag any question without an official solution.
- **Open mode:** include a concrete hands-on exercise, runnable drill, or Feynman teach-back prompt to verify real retention.

Update `index.html` to link the new lesson, reference sheets, and practice tests. After the learner completes a session, record key insights and gaps in `learning-records/0001-<slug>.md`.

## 5. Hand over

Share the workspace path, the roadmap in one line per day or module, and the exact file to open today (`index.html` or the new lesson; open it via CLI when possible). Tell the user how to run the next session: return to this folder with `study` to start with a quick recall check and move to the next topic.
