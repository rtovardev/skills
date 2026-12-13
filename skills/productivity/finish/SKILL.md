---
name: finish
description: Work through an agreed BRIEF.md until it is done, even if it takes hours, and leave you a recap.
disable-model-invocation: true
argument-hint: "Path to a BRIEF.md, or nothing for the one in this session"
---

# Finish

When the user types this, they approve the brief. From here you work alone until the goal is met or a stop condition is reached.

## 1. Open the brief

Use the given path, or the `BRIEF.md` of this session or folder. If there are several, ask which one. If there is none, call the Skill tool with "align" and end once the brief is written.

If it has open questions, ask them before starting; the user can accept all your recommendations at once. Move the answers to "Decisions". Then set the status to `in progress` and note the start time from `date`. If it was already in progress, continue from "Progress".

## 2. Work the plan

Follow the steps in order and call the skill each one names. When a step closes, tick it and write its evidence under "Progress": a path, a command's output or a screenshot. That lets another session continue if this one is cut off.

Hand large reading and independent steps to subagents with a fresh context. Give them paths instead of pasted content.

When something gets in the way:

| Situation | What you do |
|---|---|
| A decision of the user's is missing | Note it as pending and go on with the steps that do not depend on it |
| A step waits for approval, such as submitting | Leave it ready to approve and go on to the recap |
| A step fails twice | Change the approach once. If it fails again, note it as blocked and go on |
| Only blocked or pending steps are left | Stop |
| The time limit is reached | Close the current step and stop |
| The plan turns out to be wrong | Adjust the steps if the goal and the decisions still hold; if those change, stop |

## 3. Check

Run every item under "Checks". Then ask a subagent with a fresh context to compare the result with the brief, requirement by requirement, without telling it your conclusions. Fix what falls short of the brief and check again; ideas beyond the brief go to the recap.

**Done when** every requirement and every check has evidence newer than the last change to the result, or is noted as blocked.

## 4. Close

Set the status to `finished` or `stopped` and call the Skill tool with "recap-session". Whatever is reserved for the user is left ready for their approval.
