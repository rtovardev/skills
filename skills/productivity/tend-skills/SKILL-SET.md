# A healthy skill set

The structure is the one of [mattpocock/skills](https://github.com/mattpocock/skills). It is settled here, so a run applies it and spends no time comparing structures.

## Folders

Group skills by the moment you reach for them, and keep the folder count low.

| Folder | Holds | Linked to agents |
|---|---|---|
| `engineering/` | Daily code work | Yes |
| `productivity/` | Daily work that is not code | Yes |
| `in-progress/` | Drafts good enough to try | Yes |
| `misc/` | Rarely used, read by path | No |
| `deprecated/` | Retired, waiting to be deleted | No |

A company set can use its business domains instead, such as `sales/` or `finance/`. Pick one scheme per repo.

One skill lives in one place, and agents get links to it. Third-party skills stay in their own source and are updated from there.

## Who invokes it

| | User-invoked | Model-invoked |
|---|---|---|
| Started by | Only the person, by name | The agent, another skill, or the person |
| Costs | Something to remember | Context on every turn |
| Use it for | Starting long work, taking decisions, anything that publishes | Reference and steps that others need |
| Set with | `disable-model-invocation: true`, and `allow_implicit_invocation: false` in `agents/openai.yaml` for Codex | A description with its triggers |

A user-invoked skill can call model-invoked ones, never the reverse. So shared knowledge belongs in a model-invoked skill, or in a file inside the skill that owns it. Past about seven user-invoked skills, or when the user keeps asking which one to use, add a **router**: one skill that says which to use and when.

## Signs of trouble

| Sign | Usual move |
|---|---|
| Two descriptions would fire on the same request | Merge, or split by a clear trigger |
| Two skills give opposite rules | Keep the rule in one; point to it from the other |
| It names files, tools or people that are gone | Rewrite or retire |
| Never used, and its moment has come and gone | Retire |
| Never used, and its description does not say when | Fix the description first |
| It says "retired" but something still runs, or it depends on work not merged yet | Tell the owner before touching it |
| The skill and another document give different rules | Pick the owner of the rule; the other points to it |
| The agent must obey it, but nothing triggers it | Change the invocation, or call it from another skill |
| `SKILL.md` runs past 150 lines or mixes several cases | Move reference to its own file |
| The user keeps correcting the same thing after it runs | Put the correction in the skill |

## Retiring

Move it to the archive the repo already has, or to `deprecated/` if it has none. Fix the pointers, and delete it once its replacement has done a real job.
