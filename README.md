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

Matt Pocock covers the codebase. These ten self-contained skills are organized into three domains — **wiki**, **productivity**, and **git** — covering a personal wiki that remembers your context and picks your starter skills, a loop to agree on long work and run it to done, web research you can check, a study workflow for any topic or exam, and safe Git guardrails that isolate work before editing and verify changes through push.

Short enough to read before you install them. Zero external skill dependencies. They work in Claude Code, Codex, and any agent that supports [Agent Skills](https://agentskills.io).

## Start here: your personal wiki

A chat starts from zero every time. A **personal wiki** is one folder of plain text where your agent already knows you. Make an empty folder — or open one you already use for notes — install the skills in it and open your agent there:

```bash
mkdir my-wiki && cd my-wiki
npx skills@latest add rtovardev/skills
```

Then type `/wiki` (`$wiki` in Codex). It adapts to whatever is in the folder: builds a fresh wiki from scratch (including recommending and installing a short starter set of skills after you approve each one), adopts an existing notes folder without overwriting files, or audits and prunes an active wiki:

```text
my-wiki/
├── AGENTS.md        who you are, what you are working on, how you want to work
├── memory/          an LLM wiki: one page per topic, linked from an index
├── sources/         your original material
└── .agents/skills/  what you taught it to do
```

- **`/wiki`** sets up a new personal wiki (context, memory, and skills), adopts an existing notes/context folder, or audits and prunes what is stale, duplicated, or lost.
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

## Safe Git guardrails

- **`git-start`** runs before the first edit in a Git repo: fetches, checks status and worktrees, preserves unrelated uncommitted work, and isolates edits on a branch or worktree while honoring repo rules.
- **`git-ship`** runs when committing or pushing: reviews the full diff for scope and safety, runs the repo's checks, commits only reviewed files, and verifies the commit SHA reached the remote — without ever granting permission to commit, push, or merge.

## Code vs. everything else

| Kind of work | Skills |
| --- | --- |
| **Code** | [Matt Pocock's skills](https://github.com/mattpocock/skills) (`grill-me`, `to-spec`, `tdd`, `pr`) + `git-start`, `git-ship`, `recap-session`, `document-work` & `/tend-skills` |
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

Add `-g` to have them in every project. To update, run `npx skills@latest update`, and run `add` again to pick up new or relocated skills.

</details>

<details>
<summary><strong>Claude Code plugin</strong></summary>

```bash
claude plugin marketplace add rtovardev/skills
claude plugin install rtovar-skills@rtovar
```

</details>

Type `/align` before your next long task. In Codex, write `$` instead of `/`.

> **Upgrading from v0.7?** `wiki` and `document-work` moved into `skills/wiki/`, and `git-start` + `git-ship` arrived in `skills/git/`. Run `npx skills@latest add rtovardev/skills` (add `-g` for global installs) or `claude plugin update rtovar-skills@rtovar` to refresh the relocated paths and install the new Git skills. *(Upgrading from v0.5? Remove the old names with `npx skills remove setup-wiki tend-wiki exam-prep`.)*

## Reference

**User-invoked** skills run only when you type them. **Model-invoked** skills can be typed by you or picked up by the agent when the task fits.

### Wiki

**User-invoked**

- **[/wiki](skills/wiki/wiki/SKILL.md)**: Set up a personal wiki from scratch (context, memory, and skills), adopt an existing notes folder, or audit and tend an active wiki.

**Model-invoked**

- **[document-work](skills/wiki/document-work/SKILL.md)**: Write down what a session decided or learned, in the place you already keep notes.

### Productivity

**User-invoked**

- **[/finish](skills/productivity/finish/SKILL.md)**: Work through an agreed `BRIEF.md` until it is done, checking each requirement with evidence.
- **[/tend-skills](skills/productivity/tend-skills/SKILL.md)**: Audit your skills against real session logs, then add, merge, move, or retire only what you approve.

**Model-invoked**

- **[align](skills/productivity/align/SKILL.md)**: Agree on a long piece of work before starting via frontier decision rounds and write the contract to `BRIEF.md`.
- **[recap-session](skills/productivity/recap-session/SKILL.md)**: Recap a work session or dense discussion with verified state, next steps, an honest read, decisions, and suggestions.
- **[study](skills/productivity/study/SKILL.md)**: Build and run a stateful study workspace for any topic or exam, with source-grounded lessons, spaced recall, practice verification, and `index.html`.
- **[web-research](skills/productivity/web-research/SKILL.md)**: Research a decision on the web, with the stack agreed first, subagents, a verifier, and a sentence, link and date behind every fact.

### Git

**Model-invoked**

- **[git-start](skills/git/git-start/SKILL.md)**: Prepare a safe Git branch or worktree before editing files, preserving other uncommitted changes and honoring repo rules.
- **[git-ship](skills/git/git-ship/SKILL.md)**: Review the full diff, run repo checks, commit, and verify a Git push reached the remote, honoring repo rules and approval gates.

> **Privacy & requirements (`tend-skills`):** Its audit script requires Python 3.9+, reads only your local Claude Code and Codex logs, and sends nothing over the network. Searching [skills.sh](https://skills.sh/) sends only the general terms your agent searches for.

## En español

Diez skills autocontenidas en tres dominios —**wiki**, **productividad** y **git**— para trabajar con IA más allá del código y cuidar tus repositorios. Te responden en tu idioma.

- **Tu wiki personal (`wiki/`):** `/wiki` crea tu carpeta de contexto y memoria desde cero, recomienda e instala solo las skills que apruebes, adopta notas existentes o poda una wiki activa; `document-work` guarda lo que vale la pena.
- **Trabajo largo (`productivity/`):** `align` acuerda el encargo en rondas por frontera y lo deja en `BRIEF.md`, `/finish` lo ejecuta y verifica, y `recap-session` te entrega estado real, lectura realista, decisiones y sugerencias.
- **Investigar y estudiar (`productivity/`):** `web-research` investiga decisiones con fuentes verificables; `study` monta un espacio de estudio con recall espaciado y panel `index.html`; `/tend-skills` audita tus skills contra tu uso real.
- **Git sin sustos (`git/`):** `git-start` aísla tu trabajo en rama o worktree antes de editar sin tocar cambios ajenos; `git-ship` revisa el diff completo, corre los checks del repo, hace commit y verifica que el push llegó al remoto, siempre respetando las reglas y permisos del repo.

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
