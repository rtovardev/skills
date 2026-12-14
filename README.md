<p>
  <a href="https://ricardotovar.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/logo-light.svg">
      <img alt="Ricardo Tovar // IA sin humo" src="assets/logo-light.svg" width="387">
    </picture>
  </a>
</p>

# Agent Skills Beyond Code

[![skills.sh](https://img.shields.io/badge/skills.sh-rtovardev%2Fskills-0A1628)](https://skills.sh/rtovardev/skills)

Matt Pocock covers the codebase. These four skills cover the rest of the work — aligning long tasks, running them to done, recapping sessions, and keeping your skill set small.

Short enough to read before you install them. They work in Claude Code, Codex, and any agent that supports [Agent Skills](https://agentskills.io).

## The loop

```text
align (BRIEF.md) → /finish (execute & verify) → recap-session (1-screen state)
```

- **`align`** studies the request, asks only the decisions that matter, and writes the agreement to `BRIEF.md`.
- **`/finish`** works through `BRIEF.md` end to end, checks every requirement with evidence, and stops where you agreed.
- **`recap-session`** inspects real file state and shows on one screen what is done, what is untested, and what needs your decision.
- **`/tend-skills`** runs on the side to keep your skill set small — measuring real usage and proposing numbered adds, merges, or retirements.

## Code vs. Everything else

| Kind of work | Skills |
| --- | --- |
| **Code** | [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `write-a-prd`, `tdd`) + `recap-session` & `/tend-skills` |
| **Everything else** *(reports, proposals, research, workshops)* | `align` → `/finish` → `recap-session` |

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

Type `/align` before your next long task, or `/tend-skills` to prune the skills you already have. In Codex, write `$` instead of `/`.

## Reference

**User-invoked** skills run only when you type them. **Model-invoked** skills can be typed by you or picked up by the agent when the task fits.

### Productivity

**User-invoked**

- **[/finish](skills/productivity/finish/SKILL.md)**: Work through an agreed `BRIEF.md` until it is done, checking each requirement with evidence.
- **[/tend-skills](skills/productivity/tend-skills/SKILL.md)**: Audit your skills against real session logs, then add, merge, move, or retire only what you approve.

**Model-invoked**

- **[align](skills/productivity/align/SKILL.md)**: Agree on a long piece of work before starting and write the contract to `BRIEF.md`.
- **[recap-session](skills/productivity/recap-session/SKILL.md)**: Recap a session from real file state so you can pick it up in a minute.

> **Privacy & requirements (`tend-skills`):** Its audit script requires Python 3.9+, reads only your local Claude Code and Codex logs, and sends nothing over the network. Searching [skills.sh](https://skills.sh/) sends only the general terms your agent searches for.

## En español

Cuatro skills para trabajo real más allá del código: `align` acuerda un encargo largo en un `BRIEF.md`, `/finish` lo ejecuta y verifica hasta terminarlo, y `recap-session` resume en una pantalla en qué quedó todo.
`/tend-skills` audita tus skills según tu uso real para mantener tu colección limpia y útil.
Están pensadas para usarse junto a las skills de código de Matt Pocock y te responden en tu idioma.

## Credits

Inspired by [Matt Pocock's skills](https://github.com/mattpocock/skills), which handle the engineering side and gave this repo its bucket layout and invocation model. These skills integrate with his `grilling` and `writing-for-agents` when installed, and work standalone without them.

---

<p>
  <a href="https://ricardotovar.vercel.app"><img alt="Ricardo Tovar" src=".claude-plugin/icon.png" width="56"></a>
</p>

[Ricardo Tovar](https://ricardotovar.vercel.app) · [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai) · [X](https://x.com/rtovardev) · [Instagram](https://www.instagram.com/ricardotovar.ai) · [MIT License](LICENSE)
