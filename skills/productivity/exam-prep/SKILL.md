---
name: exam-prep
description: Prepare for an exam by gathering your course material into a study workspace with a day-by-day plan, first lesson, and practice test. Use when the user has an exam, midterm, or certification coming up.
---

# Exam Prep

The result is a **study workspace** for one exam, with all sources indexed, a realistic day-by-day plan, a first lesson, and a grounded practice test. Write everything in the user's language.

## 1. Gather what's on the exam

If a study workspace for this exam already exists, **continue it**: read `MISSION.md`, `NOTES.md`, and any prior session records, fill in what is missing from the steps below, and keep existing lessons intact.

Otherwise, gather the material covering this exam from the user's local files, course folder, or links they share: syllabus, slides, lecture notes, study guides, assignments, past exams, and announcements. If key sources are missing or inaccessible, work with what is available and tell the user clearly what you could not see.

**Done when** you have the exam date, format, and topic list, with each topic pointing to its source. Mark what the instructor emphasized, repeated, or previously tested.

## 2. Ask what only the student knows

In a single message, ask:

- What did the instructor say in class (or what exam tips exist) that is not in the files?
- Which topics do you already feel solid on, and which ones are hardest?
- How much time do you have each day until the exam?

With those answers, recommend a day-by-day study plan. Present it as a suggestion they can adjust, not a rigid schedule.

## 3. Build the study workspace

Create a dedicated folder for the exam (for example `<subject>/<exam>/` inside the user's study or wiki directory). If the agent has a `/teach` skill installed, follow its workspace format; otherwise create plain Markdown files with this structure:

- `MISSION.md`: the goal (passing or mastering the exam), exam date, format, and full topic list with sources.
- `RESOURCES.md`: each source with its path or reference. Leave original PDFs or slides where they live; extract plain text into `sources/txt/` when needed for quick lookup.
- `NOTES.md`: strong topics, weak topics, instructor hints, and the day-by-day plan.
- `lessons/`: folder for session lessons and worked exercises.

Link the new folder from the subject's `README.md` or study index if one exists.

**Done when** every topic from step 1 has a source in `RESOURCES.md` and a day in the plan.

## 4. First lesson and practice test

Write the first lesson on the highest-weight weak topic: clear explanation grounded in the sources, worked examples, and quick check questions. If `/teach` is installed, follow its lesson method.

Also build a **practice test** in the real format of the exam: every question comes from the sources, and every answer cites its exact source.

**Done when** you have solved the practice test yourself using only the sources, and your answers match the course solutions. Flag any question that has no official solution to verify against.

## 5. Hand over

Share the workspace path, the plan in one line per day, and the exact file to open today. Tell the user how to run the next sessions — with `/teach` inside that folder if installed, or by opening the next day's topic in the workspace.
