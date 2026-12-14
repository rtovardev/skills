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

Matt Pocock covers the codebase. These eight skills cover productivity, studying, and personal organization with AI beyond code: a personal wiki that remembers your context, a loop to agree on long work and run it to done, and a study workflow for exams.

Short enough to read before you install them. They work in Claude Code, Codex, and any agent that supports [Agent Skills](https://agentskills.io).

## Start here: your personal wiki

A chat starts from zero every time. A **personal wiki** is one folder of plain text where your agent already knows you. Make an empty folder — or open one you already use for notes — install the skills in it and open your agent there:

```bash
mkdir my-wiki && cd my-wiki
npx skills@latest add rtovardev/skills
```

Then type `/setup-wiki` (`$setup-wiki` in Codex). It builds a fresh wiki from up to seven questions, or audits an existing folder and proposes concrete improvements without overwriting your files:

```text
my-wiki/
├── AGENTS.md        who you are, what you are working on, how you want to work
├── memory/          an LLM wiki: one page per topic, linked from an index
├── sources/         your original material
└── .agents/skills/  what you taught it to do
```

- **`/setup-wiki`** interviews you and builds your personal wiki, or audits an existing notes/context folder and adds only what improves it.
- **`document-work`** writes down decisions and facts worth keeping. No personal wiki needed: it follows whatever place your repo already uses for notes.
- **`/tend-wiki`** audits your personal wiki or existing notes system, finds what is stale, duplicated or lost, and applies only what you approve.

No app and no lock-in: you can read, edit and move every file. Keep the folder in a **private** repo.

## The loop for long work

```text
align (BRIEF.md) → /finish (execute & verify) → recap-session (1-screen state) → document-work (what lasts)
```

- **`align`** studies the request, asks only the decisions that matter, and writes the agreement to `BRIEF.md`.
- **`/finish`** works through `BRIEF.md` end to end, checks every requirement with evidence, and stops where you agreed.
- **`recap-session`** inspects real file state and shows on one screen what is done, what is untested, and what needs your decision.
- **`exam-prep`** gathers your course material into a study workspace with a day-by-day plan, first lesson on your highest-weight weak topic, and a source-grounded practice test.
- **`/tend-skills`** runs on the side to keep your skill set small: it measures real usage and proposes numbered adds, merges or retirements.

## Code vs. everything else

| Kind of work | Skills |
| --- | --- |
| **Code** | [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `to-spec`, `tdd`) + `recap-session`, `document-work` & `/tend-skills` |
| **Everything else** *(reports, proposals, research, workshops)* | `/setup-wiki` once, then `align` → `/finish` → `recap-session` |
| **Studying & exams** *(midterms, finals, certifications)* | `exam-prep` (standalone or paired with `/teach`) |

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

Type `/align` before your next long task. In Codex, write `$` instead of `/`.

## Reference

**User-invoked** skills run only when you type them. **Model-invoked** skills can be typed by you or picked up by the agent when the task fits.

### Productivity

**User-invoked**

- **[/finish](skills/productivity/finish/SKILL.md)**: Work through an agreed `BRIEF.md` until it is done, checking each requirement with evidence.
- **[/setup-wiki](skills/productivity/setup-wiki/SKILL.md)**: Set up your personal wiki — context, memory and skills in one folder — or audit and improve an existing system.
- **[/tend-skills](skills/productivity/tend-skills/SKILL.md)**: Audit your skills against real session logs, then add, merge, move, or retire only what you approve.
- **[/tend-wiki](skills/productivity/tend-wiki/SKILL.md)**: Audit and tend your personal wiki or existing notes system, fixing what is stale, duplicated or lost.

**Model-invoked**

- **[align](skills/productivity/align/SKILL.md)**: Agree on a long piece of work before starting and write the contract to `BRIEF.md`.
- **[document-work](skills/productivity/document-work/SKILL.md)**: Write down what a session decided or learned, in the place you already keep notes.
- **[exam-prep](skills/productivity/exam-prep/SKILL.md)**: Gather course material into a study workspace with a day-by-day plan, first lesson, and practice test.
- **[recap-session](skills/productivity/recap-session/SKILL.md)**: Recap a session from real file state so you can pick it up in a minute.

> **Privacy & requirements (`tend-skills`):** Its audit script requires Python 3.9+, reads only your local Claude Code and Codex logs, and sends nothing over the network. Searching [skills.sh](https://skills.sh/) sends only the general terms your agent searches for.

## En español

Ocho skills de productividad, estudio y organización personal con IA más allá del código. Te responden en tu idioma.

- **Tu wiki personal:** `/setup-wiki` te entrevista y arma una carpeta con tu contexto y tu memoria — o audita el sistema que ya tienes y propone mejoras concretas; `document-work` guarda lo que vale la pena; `/tend-wiki` la mantiene limpia y al día.
- **Trabajo largo:** `align` acuerda el encargo en un `BRIEF.md`, `/finish` lo ejecuta y verifica, y `recap-session` resume en una pantalla en qué quedó todo.
- **Estudio y exámenes:** `exam-prep` reúne el material de tu curso en un espacio de estudio con plan día a día, primera lección y simulacro basado en tus fuentes.
- **Tus skills:** `/tend-skills` las audita según tu uso real.

¿Dudas, ideas o algo no funcionó? [Abre un issue](https://github.com/rtovardev/skills/issues/new/choose) en español o en inglés, o escríbeme por [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai).

## Community

These skills are free and open for everyone, and I maintain them: I use them every day, and I read every issue. Questions, feedback and bug reports are welcome in English or Spanish, through [an issue](https://github.com/rtovardev/skills/issues/new/choose) or [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai). To propose a change, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Inspired by [Matt Pocock's skills](https://github.com/mattpocock/skills), which handle the engineering side and gave this repo its bucket layout and invocation model. The memory in `/setup-wiki` follows [Andrej Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). These skills integrate with his `grilling` and `writing-for-agents` when installed, and work standalone without them.

---

<p>
  <a href="https://ricardotovar.vercel.app"><img alt="Ricardo Tovar" src=".claude-plugin/icon.png" width="56"></a>
</p>

[Ricardo Tovar](https://ricardotovar.vercel.app) · [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai) · [X](https://x.com/rtovardev) · [Instagram](https://www.instagram.com/ricardotovar.ai) · [MIT License](LICENSE)
