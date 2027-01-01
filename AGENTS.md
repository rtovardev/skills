Skills live in `skills/<domain>/<name>/`, grouped into three promoted domains: `wiki/`, `productivity/`, and `git/`. Use `in-progress/` for drafts not yet promoted and `deprecated/` for skills waiting to be deleted.

- Every skill in `wiki/`, `productivity/`, or `git/` appears in `README.md` and in `.claude-plugin/plugin.json`.
- A user-invoked skill sets `disable-model-invocation: true` and `allow_implicit_invocation: false` in `agents/openai.yaml`.
- This repo is public: no private data, clients, local paths or credentials, in files or in examples.
- Before a commit: `python3 -m unittest discover -s tests` and `claude plugin validate . --strict`.
- Once per clone: `pipx install betterleaks-cli==2.0.3` and `git config core.hooksPath "$(git rev-parse --path-format=absolute --git-common-dir)/../.githooks"`. The hook stops a push that carries keys, local paths or private links; the rules are in `.betterleaks.toml`.
- Before you publish a pull request, issue or comment, check its text too: `betterleaks stdin -c .betterleaks.toml --redact < text.md`. No rule knows the name of a client or a private project, so read for those yourself.
