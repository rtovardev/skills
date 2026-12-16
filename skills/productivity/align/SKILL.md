---
name: align
description: Agree on a long piece of work before doing it and write the agreement to BRIEF.md. Use at the start of substantial work whose deliverable is not a software product (even when it uses code, scripts, or tools), or when another skill asks for it.
---

# Align

Turn a request into a **brief**: what the user and the agent agreed, written so that another session can execute it without asking anything. Write it in the user's language.

## 1. Study

Read the whole request, its attachments, earlier work of the same kind, whatever notes or memory the user's `AGENTS.md` points to, and which installed skills or tools apply to each part of the job.

Finding **facts** is your job, never the user's. When a question needs a fact from files, repos, or tools, look it up directly — or dispatch a subagent with a fresh context — instead of asking the user.

### 1b. Research the best stack before touching anything

Before proposing the plan, research the best tools, skills, plugins, and MCPs for this specific job. Check the user's skill sources (`rtovardev/skills`, `mattpocock/skills`, `personal-wiki/Skills/`, and `mart-wiki` for MART work) plus ecosystem tools relevant to the task.

Do not install anything silently. In Step 2 or Step 3, propose the exact stack you recommend and explain **why** each piece earns its spot (what it speeds up, prevents, or replaces). Only download, enable, or wire up those skills, plugins, or MCPs in the repo, sandbox, or environment after the user approves the brief.

**Done when** every requirement has its source, available skills/tools are identified, and you have the list of decisions still unanswered.

## 2. Show what you understood

In ten lines or fewer: what is being asked, what you found, any contradictions, and the approach you recommend. This is where the user corrects a misreading.

## 3. Ask (frontier rounds)

If the user is away, skip the interview: put each open decision in the brief under "Open questions" with your recommendation, along with any contradiction from step 2.

Otherwise, map the unresolved decisions as a **decision tree** and work it in **rounds**. The **frontier** is every decision whose prerequisites are already settled — questions you can ask *now* without guessing answers you have not heard yet. Ask the whole frontier in one numbered round, worded so "yes" accepts your recommendation:

```markdown
❓ **Q1** - **<question title>**: <question body and options>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body and options>

➡️ <your recommended answer>
```

Wait for the user's answers, recompute the frontier, and run the next round until the frontier is empty. Walk these branches and skip any the request already settles:

- **Approach**: the thesis, angle, or structure.
- **The user's part**: the opinions, experiences, or data only they have. Anything written in first person comes from here.
- **Scope**: what is in and what is out.
- **Format, tools & code**: deliverables, length, destination, and whether producing them involves scripts, HTML/PDF generation, data analysis, automations, or external services (plus any environment or credential limits).
- **Checks**: concrete, verifiable conditions to call it finished (rendered output, script checks, rubric, links).
- **Limits**: how many hours, and which decisions mean stopping.

**Done when** every decision is either taken or listed as an open question, and nothing material is silently assumed.

## 4. Write the brief

Create `BRIEF.md` in the work folder, following [BRIEF-FORMAT.md](BRIEF-FORMAT.md). Name the relevant skill or tool in each step of the plan, with a concrete `Done when` condition. Set the status to `agreed`, or `proposed` while it has open questions.

**Done when** an agent without this conversation could finish the work from `BRIEF.md` and the answers to its open questions.

## 5. Hand it over

Show the goal, the plan, and the time limit, with a link to `BRIEF.md`. Close with: "Type `/finish` and I will do it, or tell me what to change." Doing the work waits for that answer.
