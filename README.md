# Skills

Agent skills I use every day, small enough to read before you install them. They work in Claude Code, Codex and any agent that supports [Agent Skills](https://agentskills.io).

[![skills.sh](https://skills.sh/b/rtovardev/skills)](https://skills.sh/rtovardev/skills)

## Install

```sh
npx skills add rtovardev/skills
```

Add `-g` to have them in every project, and run `npx skills update` to get new versions.

<details>
<summary><strong>As a Claude Code plugin</strong></summary>

```sh
claude plugin marketplace add rtovardev/skills
claude plugin install rtovar-skills@rtovar
```

Pick one way: installing both gives you every skill twice.

</details>

## Skills

### [tend-skills](skills/productivity/tend-skills/SKILL.md)

Skill sets grow like weeds: two skills that do the same, one that nobody opens, one that names a tool you dropped. Type `/tend-skills` (`$tend-skills` in Codex) and your agent will:

1. **Audit** the skills you have and count how often you use them, from your local Claude Code and Codex logs.
2. **Look outside**, at sets such as Matt Pocock's and at [skills.sh](https://skills.sh/), for a better structure and for skills that already solve your gaps.
3. **Ask** how you want to work.
4. **Propose** numbered moves, each with its evidence: install, create, merge, rewrite, move or retire.
5. **Apply** only the numbers you approve.

Nothing changes before step 5. The audit script needs Python 3.9 or newer and sends nothing over the network. Searching skills.sh sends only the general words your agent searches for. Like any work you give an agent, what it reads goes to the model you use.

You can also run the inventory by itself:

```sh
python3 skills/productivity/tend-skills/scripts/skill_audit.py --skills ~/.agents/skills --sessions
```

## En español

Skills para agentes que uso a diario. `tend-skills` revisa tus skills contra tu trabajo real, las compara con las que ya existen y te propone qué agregar, unir, reordenar o quitar. Solo aplica lo que apruebas.

## Credits

The folder structure, the two kinds of invocation and the router idea come from [Matt Pocock's skills](https://github.com/mattpocock/skills). `tend-skills` uses his `grilling` and `writing-for-agents` when you have them installed, and works without them.

## License

[MIT](LICENSE)
