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

Matt Pocock covers the codebase. These eight self-contained skills cover productivity, research, studying, and personal organization with AI beyond software engineering: a personal wiki that remembers your context, a loop to agree on long work and run it to done, web research you can check, and a study workflow for any topic or exam.

Short enough to read before you install them. Zero external skill dependencies. They work in Claude Code, Codex, and any agent that supports [Agent Skills](https://agentskills.io).

## Start here: your personal wiki

A chat starts from zero every time. A **personal wiki** is one folder of plain text where your agent already knows you. Make an empty folder — or open one you already use for notes — install the skills in it and open your agent there:

```bash
mkdir my-wiki && cd my-wiki
npx skills@latest add rtovardev/skills
```

Then type `/wiki` (`$wiki` in Codex). It adapts to whatever is in the folder: builds a fresh wiki from scratch, adopts an existing notes folder without overwriting files, or audits and prunes an active wiki:

```text
my-wiki/
├── AGENTS.md        who you are, what you are working on, how you want to work
├── memory/          an LLM wiki: one page per topic, linked from an index
├── sources/         your original material
└── .agents/skills/  what you taught it to do
```

- **`/wiki`** sets up a new personal wiki, adopts an existing notes/context folder, or audits and prunes what is stale, duplicated, or lost.
- **`document-work`** writes down decisions and facts worth keeping. No personal wiki needed: it follows whatever place your repo already uses for notes.

No app and no lock-in: you can read, edit and move every file. Keep the folder in a **private** repo.

## The loop for long work

```text
align (BRIEF.md) → /finish (execute & verify) → recap-session (state, read & decisions) → document-work (what lasts)
```

- **`align`** studies the request, runs frontier rounds of decisions (including tools/scripts when non-software deliverables use code), and writes the agreement to `BRIEF.md`.
- **`/finish`** works through `BRIEF.md` end to end, checks every requirement with evidence, and stops where you agreed.
- **`recap-session`** works both when closing long work and when pausing a dense discussion: verifies real file state, lays out key points, next steps, an honest realistic read, prioritized decisions with recommendations, and optional suggestions.
- **`study`** builds and runs a stateful study workspace for any topic, course, or exam — open mode or deadline mode, local source ingestion, diagnostic roadmap, spaced recall checks on return, practice verification, and a navigable `index.html`.
- **`web-research`** agrees on the goal and the tools before searching, sends subagents to the original sources, has a fresh one verify the draft, and remembers which tools you accepted or turned down.
- **`/tend-skills`** runs on the side to keep your skill set small: it measures real usage and proposes numbered adds, merges or retirements.

## Code vs. everything else

| Kind of work | Skills |
| --- | --- |
| **Code** | [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `to-spec`, `tdd`) + `recap-session`, `document-work` & `/tend-skills` |
| **Everything else** *(reports, proposals, research, workshops)* | `/wiki`, then `align` → `/finish` → `recap-session` |
| **A decision that depends on public facts** *(a provider, a price, a requirement)* | `web-research` |
| **Studying & exams** *(topics, books, midterms, certifications)* | `study` (open mode or deadline mode) |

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

> **Upgrading from v0.5?** `setup-wiki` and `tend-wiki` were merged into `/wiki`, and `exam-prep` evolved into `study`. Run `npx skills@latest add rtovardev/skills` to pick up the new names and remove the old ones with `npx skills remove setup-wiki tend-wiki exam-prep`.

## Reference

**User-invoked** skills run only when you type them. **Model-invoked** skills can be typed by you or picked up by the agent when the task fits.

### Productivity

**User-invoked**

- **[/finish](skills/productivity/finish/SKILL.md)**: Work through an agreed `BRIEF.md` until it is done, checking each requirement with evidence.
- **[/tend-skills](skills/productivity/tend-skills/SKILL.md)**: Audit your skills against real session logs, then add, merge, move, or retire only what you approve.
- **[/wiki](skills/productivity/wiki/SKILL.md)**: Set up a personal wiki from scratch, adopt an existing notes folder, or audit and tend an active wiki.

**Model-invoked**

- **[align](skills/productivity/align/SKILL.md)**: Agree on a long piece of work before starting via frontier decision rounds and write the contract to `BRIEF.md`.
- **[document-work](skills/productivity/document-work/SKILL.md)**: Write down what a session decided or learned, in the place you already keep notes.
- **[recap-session](skills/productivity/recap-session/SKILL.md)**: Recap a work session or dense discussion with verified state, next steps, an honest read, decisions, and suggestions.
- **[study](skills/productivity/study/SKILL.md)**: Build and run a stateful study workspace for any topic or exam, with source-grounded lessons, spaced recall, practice verification, and `index.html`.
- **[web-research](skills/productivity/web-research/SKILL.md)**: Research a decision on the web, with the stack agreed first, subagents, a verifier, and a sentence, link and date behind every fact.

> **Privacy & requirements (`tend-skills`):** Its audit script requires Python 3.9+, reads only your local Claude Code and Codex logs, and sends nothing over the network. Searching [skills.sh](https://skills.sh/) sends only the general terms your agent searches for.

## En español

Ocho skills autocontenidas de productividad, investigación, estudio y organización personal con IA más allá del desarrollo de software. Te responden en tu idioma.

- **Tu wiki personal:** `/wiki` crea tu carpeta de contexto y memoria desde cero, adopta un sistema de notas existente o poda una wiki activa; `document-work` guarda lo que vale la pena.
- **Trabajo largo:** `align` acuerda el encargo en rondas por frontera y lo deja en `BRIEF.md`, `/finish` lo ejecuta y verifica, y `recap-session` te entrega estado real, lectura realista, decisiones y sugerencias.
- **Investigar para decidir:** `web-research` acuerda contigo el objetivo y las herramientas, reparte la búsqueda entre subagentes, pasa un verificador y te da cada dato con su frase, su enlace y su fecha. Recuerda qué herramientas aceptaste y cuáles no.
- **Estudio y exámenes:** `study` monta y corre un espacio de estudio para cualquier tema o examen, con fuentes citadas, recall espaciado al retomar, verificación práctica y panel `index.html`.
- **Tus skills:** `/tend-skills` las audita según tu uso real.

¿Dudas, ideas o algo no funcionó? [Abre un issue](https://github.com/rtovardev/skills/issues/new/choose) en español o en inglés, o escríbeme por [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai).

## Community

These skills are free and open for everyone, and I maintain them: I use them every day, and I read every issue. Questions, feedback and bug reports are welcome in English or Spanish, through [an issue](https://github.com/rtovardev/skills/issues/new/choose) or [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai). To propose a change, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Inspired by [Matt Pocock's skills](https://github.com/mattpocock/skills), which handle the engineering side and gave this repo its bucket layout and invocation model. The frontier interview method in `align` is adapted from his `grilling` skill, and the learning-science backbone in `study` is adapted from his `teach` skill (extended with open/deadline modes, local source ingestion, diagnostic roadmaps, spaced recall checks on return, and a navigable dashboard). The memory in `/wiki` follows [Andrej Karpathy's LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Every skill in this repo works completely standalone.

---

<p>
  <a href="https://ricardotovar.vercel.app"><img alt="Ricardo Tovar" src=".claude-plugin/icon.png" width="56"></a>
</p>

[Ricardo Tovar](https://ricardotovar.vercel.app) · [LinkedIn](https://www.linkedin.com/in/ricardotovar-ai) · [X](https://x.com/rtovardev) · [Instagram](https://www.instagram.com/ricardotovar.ai) · [MIT License](LICENSE)
