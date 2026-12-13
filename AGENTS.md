Skills live in `skills/<bucket>/<name>/`, with the buckets of [mattpocock/skills](https://github.com/mattpocock/skills): `engineering/`, `productivity/`, `in-progress/`, `misc/` and `deprecated/`. Create a bucket when its first skill arrives.

- Every skill in `engineering/` or `productivity/` appears in `README.md` and in `.claude-plugin/plugin.json`.
- A user-invoked skill sets `disable-model-invocation: true` and `allow_implicit_invocation: false` in `agents/openai.yaml`.
- This repo is public: no private data, clients, local paths or credentials, in files or in examples.
- Before a commit: `python3 -m unittest discover -s tests` and `claude plugin validate . --strict`.
