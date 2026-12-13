<p>
  <a href="https://ricardotovar.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/logo-light.svg">
      <img alt="Ricardo Tovar. IA sin humo." src="assets/logo-light.svg" width="369">
    </picture>
  </a>
</p>

# Skills For Real Work

[![skills.sh](https://img.shields.io/badge/skills.sh-rtovardev%2Fskills-0A1628)](https://skills.sh/rtovardev/skills)

The agent skills I use every day to hand real work to an agent, and to keep my skill set small.

They are short enough to read before you install them, and they work in Claude Code, Codex and any agent that supports [Agent Skills](https://agentskills.io). Take them apart and make them yours.

I build with AI and teach how, in Spanish, at [ricardotovar.vercel.app](https://ricardotovar.vercel.app).

## Installation (30-second setup)

Pick one way. Installing both gives you every skill twice.

<details open>
<summary><strong>Any agent</strong></summary>

```bash
npx skills@latest add rtovardev/skills
```

Add `-g` to have them in every project. To update, run `npx skills@latest update`, and run `add` again to pick up new skills.

</details>

<details>
<summary><strong>Claude Code plugin</strong></summary>

```bash
claude plugin marketplace add rtovardev/skills
claude plugin install rtovar-skills@rtovar
```

</details>

Then type `/align` before your next long task, or `/tend-skills` to clean up the skills you already have. In Codex, write `$` instead of `/`.

## Why These Skills Exist

### #1: The agent worked for hours on the wrong thing

Long work fails at the start, when you and the agent picture different results.

[`/align`](skills/productivity/align/SKILL.md) studies the request, asks you only the decisions, and writes the agreement to a `BRIEF.md`. [`/finish`](skills/productivity/finish/SKILL.md) then works through that brief alone, checks every requirement with evidence, and stops where you said it should. It is the same idea as a spec, for work that is not code: a report, a proposal, a research task.

### #2: I came back and had no idea what happened

[`/recap-session`](skills/productivity/recap-session/SKILL.md) checks the real state of the files and tells you, on one screen, what is done, what is untested and what you need to decide.

### #3: I have fifty skills and use six

Skill sets grow like weeds: two that do the same, one nobody opens, one that names a tool you dropped.

[`/tend-skills`](skills/productivity/tend-skills/SKILL.md) counts how often you use each skill, looks on [skills.sh](https://skills.sh/) for what you are missing, and proposes numbered moves with their evidence. It applies only the numbers you approve.

Its audit script needs Python 3.9 or newer, reads your local Claude Code and Codex logs, and sends nothing over the network. Searching skills.sh sends only the general words your agent searches for. Like any work you give an agent, what it reads goes to the model you use.

## Reference

**User-invoked** skills run only when you type them. **Model-invoked** skills can be typed by you or picked up by the agent when the task fits.

### Productivity

**User-invoked**

- **[finish](skills/productivity/finish/SKILL.md)**: Work through an agreed `BRIEF.md` until it is done, even if it takes hours.
- **[tend-skills](skills/productivity/tend-skills/SKILL.md)**: Audit your skills against your real work, then add, merge, move or retire only what you approve.

**Model-invoked**

- **[align](skills/productivity/align/SKILL.md)**: Agree on a piece of work before doing it, and write it to `BRIEF.md`.
- **[recap-session](skills/productivity/recap-session/SKILL.md)**: Recap a session so you can pick it up in a minute.

### Engineering

**Model-invoked**

- **[mention-issues-and-prs](skills/engineering/mention-issues-and-prs/SKILL.md)**: Name GitHub issues and PRs so you know what they are without opening them.

## En español

Skills para agentes que uso a diario. `/align` acuerda contigo un trabajo largo y `/finish` lo hace hasta terminarlo; `/recap-session` te dice en qué quedó. `/tend-skills` revisa las skills que ya tienes y te propone qué agregar, unir o quitar. Te responden en tu idioma.

## Credits

The structure of this repo and the two kinds of invocation come from [Matt Pocock's skills](https://github.com/mattpocock/skills), which I recommend for code. These skills use his `grilling` and `writing-for-agents` when you have them installed, and work without them.

---

<p>
  <a href="https://ricardotovar.vercel.app"><img alt="Ricardo Tovar" src=".claude-plugin/icon.png" width="56"></a>
</p>

[Ricardo Tovar](https://ricardotovar.vercel.app) · [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai) · [X](https://x.com/rtovardev) · [Instagram](https://www.instagram.com/ricardotovar.ai) · [MIT License](LICENSE)
