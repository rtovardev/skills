---
name: git-start
description: Prepare a safe Git branch or worktree before editing files. Use before the first edit in any Git repository to fetch, inspect status, isolate work, and preserve other uncommitted changes; skip for read-only work.
---

# Git Start

The repository's own `AGENTS.md`, `CLAUDE.md`, or contributing rules win over this skill whenever they define branch naming, worktree paths, or direct-to-default-branch workflows. Read them first.

## 1. Inspect before editing

Run read-only checks from the repository root:

```sh
git rev-parse --git-dir --git-common-dir --show-superproject-working-tree
git branch --show-current
git status --short
git worktree list
git remote -v
git fetch origin
git symbolic-ref --short refs/remotes/origin/HEAD
```

If no `origin` remote exists, `origin/HEAD` is unset, or the network is offline, note it and resolve the local default branch (`main`/`master`) as the base.

**Done when** you know whether you are already in a linked worktree (`--git-dir` differs from `--git-common-dir` and `--show-superproject-working-tree` is empty), which branch is checked out, what the default base branch is, and whether uncommitted files exist.

## 2. Preserve others' work

Treat every pre-existing modified, staged, or untracked file as another task's or person's work:

- Keep those files untouched: never revert, reset, discard, overwrite, or `git stash` them to clear the tree.
- If the checkout is dirty and is not already a dedicated worktree for this task, isolate in a new worktree rather than editing beside unrelated changes.

**Done when** no pre-existing change is altered or displaced.

## 3. Isolate on a branch or worktree

Pick the first case that applies:

1. **Already in a linked worktree assigned to this task** (on a non-default branch): stay there, verify `git branch --show-current`, and move on to the task.
2. **Repo rules explicitly allow direct edits on the default branch** for this kind of change (for example, a small note in a personal wiki) **and** the working tree is clean: follow the repo rule.
3. **Harness provides a native worktree tool** and isolation was requested: use the native tool so the harness tracks the workspace.
4. **Otherwise**, create a dedicated worktree from the latest remote default branch (`origin/<default>`, or local `<default>` when offline/no remote) in a sibling or gitignored folder so it can never be committed by accident. Use `--no-track` so the new branch never tracks `origin/<default-branch>`:

```sh
git worktree add --no-track <worktrees-dir>/<task-slug> -b <type>/<task-slug> origin/<default-branch>
```

Enter the new worktree (and in stateless shells, target that path explicitly on every later command) and confirm:

```sh
cd <worktrees-dir>/<task-slug>
git branch --show-current
git status --short
```

**Done when** `git branch --show-current` prints the intended task branch in your working directory and your editing scope is clean.
