Skills live in `skills/<domain>/<name>/`, grouped into three promoted domains: `wiki/`, `productivity/`, and `git/`. Use `in-progress/` for drafts not yet promoted and `deprecated/` for skills waiting to be deleted.

- Every skill in `wiki/`, `productivity/`, or `git/` appears in `README.md` and in `.claude-plugin/plugin.json`.
- A user-invoked skill sets `disable-model-invocation: true` and `allow_implicit_invocation: false` in `agents/openai.yaml`.
- This repo is public: no private data, clients, local paths or credentials, in files or in examples.
- Before a commit: `python3 -m unittest discover -s tests` and `claude plugin validate . --strict`.
