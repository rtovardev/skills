---
name: align
description: Agree on a piece of work before doing it, and write the agreement to BRIEF.md. Use at the start of long work that is not code, or when another skill asks for it.
---

# Align

Turn a request into a **brief**: what the user and the agent agreed, written so that another session can do the work without asking anything. Write it in the user's language.

## 1. Study

Read the whole request, its attachments, earlier work of the same kind, and whatever notes or memory the user's `AGENTS.md` points to. Finding facts is your job; decisions belong to the user.

**Done when** every requirement has its source, and you have the list of what is still unanswered.

## 2. Show what you understood

In ten lines or fewer: what is being asked, what you found, what contradicts what, and the approach you recommend. This is where the user corrects a misreading.

## 3. Ask

If the user is away, skip the questions: put each one in the brief under "Open questions" with your recommendation, along with any contradiction from step 2.

Otherwise call the Skill tool with "grilling"; if it is not installed, ask one question at a time. Bring only decisions, each with your recommendation. Walk these branches and skip the ones the request already settles:

- **Approach**: the topic, thesis or angle.
- **The user's part**: the opinion, experience or data only they have. Anything written in first person comes from here.
- **Scope**: what is in and what is out.
- **Format and destination**: files, length, and where they go.
- **Checks**: what must be true to call it finished.
- **Limits**: how many hours, and which decisions mean stopping.

**Done when** every decision is either taken or listed as an open question.

## 4. Write the brief

Create `BRIEF.md` in the work folder, following [BRIEF-FORMAT.md](BRIEF-FORMAT.md). Its status is `agreed`, or `proposed` while it has open questions.

**Done when** an agent without this conversation could finish the work from that file and the answers to its open questions.

## 5. Hand it over

Show the goal, the plan and the time limit, with a link to the file. Close with: "Type `/finish` and I will do it, or tell me what to change." Doing the work waits for that answer.
