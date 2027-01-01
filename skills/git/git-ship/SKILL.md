---
name: git-ship
description: Review everything a push would publish, run repo checks, commit, and verify a Git push reached the remote. Use when asked to commit, push, or ship changes in a Git repository, honoring repo rules and approval gates.
---

# Git Ship

The repository's own `AGENTS.md`, `CLAUDE.md`, or contributing rules win over this skill on commit style, required checks, branch policy, and PR format.

**No implied permission:** this skill never authorizes a commit, push, pull request, or merge. Execute each Git action (commit, push, PR, or merge) only when the user asked for it or the repository's rules explicitly authorize that Git action — general file-write freedom does not imply Git push or merge permission. Otherwise stop after step 2 and present the verified summary for approval.

## 1. Review everything outgoing

A push publishes every commit the remote lacks, with its message, not just the files you are about to commit. Inspect both before staging anything:

```sh
git fetch origin
git status --short
git diff
git diff --cached
git log -p --cc origin/<base>..HEAD
```

The last command shows each outgoing commit on its own. Keep it even when `git diff origin/<base>...HEAD` looks clean: that diff hides messages, and text that one commit added and a later one removed.

- `<base>` is the branch this work will merge into, usually the default branch, also when you push straight to it. If the remote does not have it yet, review the whole history: `git log -p --cc HEAD`.
- Replace `origin` if you push to another remote. Skip what cannot run without a remote or a first commit.

Read every untracked file you created as well, and open any file Git only reports as `Binary files differ`, in the commit that has it (`git show <commit>:<path>`). Check two things on every file and every outgoing commit:

- **Scope:** belongs to this task. Leave unrelated modified or untracked files unstaged and untouched, and ask before pushing a commit that is not part of it.
- **Safety:** contains no secrets, tokens, `.env` files, local machine paths, private client data, or generated clutter — especially in a public repository. This covers commit messages, file names, the branch name, and the pull request title and body.

**If an outgoing commit fails safety, do not push.** Removing the text in a new commit still publishes the old one. Tell the user which commit and file, without repeating a secret, and propose rewriting the unpushed commits; rewrite only with their approval. If it already reached the remote, say so: a secret there must be revoked.

**Done when** every file you intend to stage and every outgoing commit, message included, has been reviewed line by line and passes scope and safety.

## 2. Run repository checks

Discover and run the checks defined by the repository (`AGENTS.md`, `package.json`, `pyproject.toml`, `Makefile`, or `.github/workflows/`): tests, linters, validators, typechecks, or plugin checks. When unrelated dirty files exist or the repo offers file-scoped checks, run checks against the exact files you are shipping (and the full suite when clean and fast).

If a check fails, fix the cause and re-run until green. If the repository defines no automated checks, state that explicitly.

**Done when** every applicable check passes on the exact tree you are about to commit.

## 3. Stage and commit (when authorized)

- Stage only the reviewed files by explicit path (`git add <file>...`), never blind `git add -A` when unrelated files exist.
- Match the repository's commit format (check `AGENTS.md` or `git log -n 5 --oneline`; default to Conventional Commits).
- Commit and verify what landed:

```sh
git commit -m "<message>"
git log -1 --stat
git status --short
```

**Done when** the commit exists on the intended branch and `git log -1 --stat` lists only the reviewed files.

## 4. Push and verify the remote (when authorized)

Check the branch, remote, and any remote updates first (`git branch --show-current`, `git remote -v`, `git fetch origin`), then list what is outgoing with `git log --stat origin/<base>..HEAD`: push only if you reviewed every commit on it. Push only to the approved branch — never force-push or push straight to a protected default branch without explicit approval.

```sh
git push --no-follow-tags -u origin <branch>
git rev-parse HEAD
git ls-remote origin refs/heads/<branch>
git status --short
```

Compare the two SHAs: they must match, and the working tree should remain clean for your scope. If the user also asked for a pull request, review its title and body for safety before creating it, and follow the repository's PR rules (or a PR skill if installed); leave merging to explicit authorization.

**Done when** local `HEAD` matches `git ls-remote origin refs/heads/<branch>`, the working tree is clean for your scope, and you report branch, commit SHA, checks run, and remote verification.
