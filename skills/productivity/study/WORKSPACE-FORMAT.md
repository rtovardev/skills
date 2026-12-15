# Study Workspace Format

Every study workspace is a self-contained folder of plain text and static HTML:

```text
<topic-or-exam>/
├── index.html          # Navigable dashboard: progress, lessons, references, practice tests
├── MISSION.md          # Why you are learning this, mode (open/deadline), goal, topic list
├── RESOURCES.md        # Indexed sources with paths/URLs and what each covers
├── NOTES.md            # Strong/weak topics, hints, preferences, and adjustable roadmap
├── assets/             # Shared CSS, quiz widgets, diagram helpers reused across lessons
├── lessons/            # 0001-<slug>.html — short, focused interactive lessons
├── reference/          # Printable cheat sheets, glossaries, formulas, quick reference
├── learning-records/   # 0001-<slug>.md — what stuck, misconceptions, next ZPD target
└── sources/txt/        # Optional plain-text extracts from heavy PDFs/slides kept outside Git
```

## `MISSION.md`

```markdown
# Mission: <topic or exam>

Mode: open | deadline
Due: <date, time, and format — omit in open mode>

## Why this matters
<Real-world goal that grounds every lesson.>

## Topics
| Topic | Weight / priority | Source |
|---|---|---|
| <topic> | <high / medium / low> | <source name or path> |
```

## `RESOURCES.md`

```markdown
# Resources

| Source | Type | Path or URL | Covers |
|---|---|---|---|
| <title> | <slides / book / docs / past exam> | <path or URL> | <topics> |
```

## `NOTES.md`

```markdown
# Study Notes

## Diagnostic
- **Strong**: <topics already solid>
- **Weak**: <topics to prioritize>
- **Hints & context**: <instructor remarks, constraints, preferences>

## Roadmap
- [ ] <Day 1 or Module 1>: <topic> — <planned lesson or drill>
```

## `learning-records/NNNN-<slug>.md`

```markdown
# <NNNN> — <Topic>

Date: YYYY-MM-DD

## What stuck
- <concept or skill demonstrated>

## Gaps or misconceptions
- <what still needs spaced recall next session>

## Next ZPD target
- <what the next lesson should tackle>
```

## `index.html`

A lightweight static dashboard using `assets/` that shows:
- Mission and deadline/progress summary
- Direct links to every lesson in `lessons/`, every sheet in `reference/`, and any practice tests
- Current next step from `NOTES.md`
