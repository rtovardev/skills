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

If `origin/HEAD` is unset, use `origin/main` or `origin/master`. If there is no `origin` remote or the network is offline, note it and use the local default branch as the base.

**Done when** you know whether you are in a linked worktree (`--git-dir` differs from `--git-common-dir` and `--show-superproject-working-tree` is empty) or a normal clone, whether that checkout was set aside for this task, which branch is checked out, what the default base branch is, and whether uncommitted files exist.

## 2. Preserve others' work

Treat every pre-existing modified, staged, or untracked file as another task's or person's work:

- Keep those files untouched: never revert, reset, discard, overwrite, or `git stash` them to clear the tree.
- If the checkout is dirty and was not set aside for this task, isolate in a new worktree rather than editing beside unrelated changes.
- If you stay in a dirty checkout and the task needs a file that already has changes you cannot tie to this task, ask before editing it.

**Done when** no pre-existing change is altered or displaced.

## 3. Isolate on a branch or worktree

Pick the first case that applies:

1. **Repo rules explicitly allow direct edits on the default branch** for this kind of change (for example, a small note in a personal wiki), the working tree is clean, **and** you were not given a branch for this task: follow the repo rule.
2. **This checkout was set aside for this task** by the user, the harness, or the repo's rules: a linked worktree, a clone made for this session, as in a cloud container, or a checkout or branch the user told you to use. Do not add another worktree, unless another agent is working in this one: then use case 4. An open folder or a non-default branch is not enough: either may hold someone else's work.
   - On this task's branch: stay.
   - On any other branch or a detached `HEAD`: switch in place to the branch you were given if it exists locally or on `origin`. If not, create it with that name or `<type>/<task-slug>`: `git switch --no-track -c <branch> origin/<default-branch>`, or from `HEAD` when detached.
   - If Git refuses because of uncommitted changes, leave them alone and put that branch in a new worktree.
3. **Harness provides a native worktree tool** and isolation was requested: use the native tool so the harness tracks the workspace.
4. **Otherwise**, create a dedicated worktree from the latest remote default branch (`origin/<default>`, or local `<default>` when offline/no remote) in a sibling or gitignored folder so it can never be committed by accident. Use `--no-track` so the new branch never tracks `origin/<default-branch>`:

```sh
git worktree add --no-track <worktrees-dir>/<task-slug> -b <type>/<task-slug> origin/<default-branch>
```

Enter the new worktree (and in stateless shells, target that path explicitly on every later command).

In every case, confirm where you ended up:

```sh
git branch --show-current
git status --short
```

**Done when** `git branch --show-current` prints the intended task branch in your working directory and your editing scope is clean.
