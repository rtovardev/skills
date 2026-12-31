#!/usr/bin/env python3
"""Inventory agent skills, count how often they were used, and extract what the user typed.

Read-only. Prints names, counts and paths. Only --prompts copies session content, to the file you name.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

HOME = Path.home()
SKIP = {"node_modules", ".git", ".trash", ".staging", ".sync-backups", "deprecated", "archive", "archives"}
MAX_LINES = 150
AUDIT_READS = 8  # a session that opens more skills than this is reviewing them, not using them

# How harnesses start the messages they or other agents write in the user's turn.
AGENT_MESSAGES = ("<", "Act as the ", "Caveat:", "[Request interrupted", "[T3 Code:", "Delegated task ",
                  "This session is being continued", "# AGENTS.md instructions", "Background command completed",
                  "Context handoff", "[Historical user", "Update on pull request #")


def frontmatter(text):
    m = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    data, key = {}, None
    for line in (m[1].splitlines() if m else []):
        pair = re.match(r"([\w-]+):\s*(.*)", line)
        if pair:
            key = pair[1]
            data[key] = pair[2].strip().strip("\"'").lstrip(">|-").strip()
        elif key and line.startswith((" ", "\t")):
            data[key] = f"{data[key]} {line.strip()}".strip()
    return data


def find_skills(roots):
    """Return ({real path: skill}, [broken links]). Links to the same skill collapse into one."""
    skills, broken, seen = {}, [], set()
    for root in roots:
        for folder, dirs, files in os.walk(root, followlinks=True):
            real = os.path.realpath(folder)
            if real in seen:
                dirs[:] = []
                continue
            seen.add(real)
            broken += [str(Path(folder, n)) for n in dirs + files
                       if Path(folder, n).is_symlink() and not Path(folder, n).exists()]
            dirs[:] = [d for d in dirs if d.lower() not in SKIP]
            if "SKILL.md" in files:
                skills[real] = read_skill(Path(real))
                dirs[:] = []
    return skills, broken


def read_skill(path):
    text = (path / "SKILL.md").read_text(encoding="utf-8", errors="replace")
    meta = frontmatter(text)
    codex = path / "agents/openai.yaml"
    codex_text = codex.read_text(encoding="utf-8", errors="replace") if codex.exists() else ""
    claude_user = meta.get("disable-model-invocation", "").lower() == "true"
    codex_user = bool(re.search(r"allow_implicit_invocation:\s*false", codex_text))
    name, desc = meta.get("name") or path.name, meta.get("description", "")
    problems = []
    if not desc:
        problems.append("no description")
    if re.search(r"^[\w-]+: +[^\s\"'>|\[{].*: ", text.split("\n---", 1)[0], re.M):
        problems.append("invalid YAML: quote the value that contains a colon")
    if name != path.name:
        problems.append(f"folder is called {path.name}")
    if claude_user != codex_user:
        problems.append("user-invoked only in " + ("Claude Code" if claude_user else "Codex"))
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        problems.append(f"{lines} lines")
    body = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    for target in sorted(set(re.findall(r"`((?:references|scripts|assets|templates)/[\w./-]+\.\w+)`", text))):
        if not any((base / target).exists() for base in (path, *path.parents)):
            problems.append(f"missing file {target}")
    for target in re.findall(r"\]\(([^)\s]+)\)", body):
        target = unquote(target.strip("<>").split("#")[0])
        if target and not re.match(r"[a-z][a-z+.-]*:|/", target) and not (path / target).exists():
            problems.append(f"broken link {target}")
    return {"name": name, "path": str(path), "lines": lines, "invoked_by": "user" if claude_user else "agent or user",
            "description_chars": len(desc), "problems": problems}


def written_since(path, since):
    """A log last written before the day started (UTC, like its timestamps) holds nothing from it."""
    if not since:
        return True
    try:
        return path.stat().st_mtime >= datetime.fromisoformat(since).replace(tzinfo=timezone.utc).timestamp()
    except OSError:
        return True  # let read_lines report it


def session_files(since):
    homes = [(p, "claude") for p in HOME.glob(".claude*/projects")]
    for pattern in (".codex*/sessions", ".codex*/archived_sessions", ".codex-profiles/*/sessions",
                    ".codex-profiles/*/archived_sessions"):
        homes += [(p, "codex") for p in HOME.glob(pattern)]
    done = set()
    for base, agent in homes:
        real = os.path.realpath(base)
        if real not in done:
            done.add(real)
            for f in Path(real).rglob("*.jsonl*"):
                if f.suffix in (".jsonl", ".zst") and written_since(f, since):
                    yield f, agent


def read_lines(path):
    if path.suffix == ".zst":
        if not shutil.which("zstd"):
            return None
        out = subprocess.run(["zstd", "-dcq", str(path)], capture_output=True).stdout
        return out.decode("utf-8", "replace").splitlines()
    try:
        return path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None


def codex_texts(payload):
    return [b["text"] for b in payload.get("content") or [] if isinstance(b, dict) and isinstance(b.get("text"), str)]


def names_in(line, agent):
    """(name, day, opened) for each skill in a log line; opened means only its file was read."""
    try:
        d = json.loads(line)
    except ValueError:
        return []
    if not isinstance(d, dict):
        return []
    found = []
    if agent == "claude":
        content = (d.get("message") or {}).get("content") if isinstance(d.get("message"), dict) else None
        if d.get("type") == "assistant" and isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    given = block.get("input") or {}
                    if block.get("name") == "Skill":
                        found.append((str(given.get("skill", "")), False))
                    elif block.get("name") in ("Read", "Bash"):
                        found += [(n, True) for n in re.findall(r"/([\w-]+)/SKILL\.md", json.dumps(given))]
        elif d.get("type") == "user":
            found += [(n, False) for n in re.findall(r"<command-name>/?([\w:-]+)", json.dumps(content or ""))]
    else:
        payload = d.get("payload") or {}
        if payload.get("type") in ("function_call", "custom_tool_call", "local_shell_call"):
            found += [(n, True) for n in re.findall(r"/([\w-]+)/SKILL\.md", json.dumps(payload))]
        elif payload.get("role") == "user":
            for text in codex_texts(payload):
                found += [(n, False) for n in re.findall(r"^<skill>\s*<name>([\w:-]+)", text)]
                if not text.startswith(AGENT_MESSAGES):
                    found += [(n, False) for n in re.findall(r"(?<![\w$])\$([a-z][\w:-]*)", text)]
    day = str(d.get("timestamp", ""))[:10]
    return [(n.split(":")[-1], day, opened) for n, opened in found if n]


def session_of(path, agent, lines):
    """Return (session, the session that started it or None)."""
    parts = path.parts
    if agent == "claude":
        own = path.name.split(".")[0]
        return own, parts[parts.index("subagents") - 1] if "subagents" in parts else None
    for line in lines[:5]:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("type") == "session_meta":
            meta = d.get("payload") or {}
            source = meta.get("source")
            sub = source.get("subagent") if isinstance(source, dict) else None
            spawn = sub.get("thread_spawn") if isinstance(sub, dict) else None
            parent = (spawn or {}).get("parent_thread_id") or meta.get("parent_thread_id")
            own = meta.get("id") or path.name
            if source == "exec":  # `codex exec`: a script started it, not a person
                sub = True
            # A subagent whose parent is not recorded still is not the user.
            return own, parent or (f"parent of {own}" if sub else None)
    return path.name.split(".")[0], None


def root_of(session, parents):
    seen = set()
    while parents.get(session) and session not in seen:
        seen.add(session)
        session = parents[session]
    return session


def count_uses(since, alias):
    """Count sessions, not calls. Invoked by name and merely opened are kept apart."""
    started, opened, parents, uses, unread = defaultdict(dict), defaultdict(dict), {}, [], 0
    for f, agent in session_files(since):
        lines = read_lines(f)
        if lines is None:
            unread += 1
            continue
        session, parent = session_of(f, agent, lines)
        parents[session] = parent
        for line in lines:
            if any(mark in line for mark in ("SKILL.md", '"Skill"', "<command-name>", "<skill>", "$")):
                uses += [(session, *use) for use in names_in(line, agent) if not since or use[1] >= since]
    for session, name, day, only_opened in uses:
        name = alias.get(name, name)
        group = (opened if only_opened else started)[root_of(session, parents)]
        group[name] = max(group.get(name, ""), day)
    sessions = {root_of(s, parents) for s in parents}
    reviews = {s for s, names in opened.items() if len(names) > AUDIT_READS}
    invoked, read, last = Counter(), Counter(), {}
    for session in sessions:
        seen = {} if session in reviews else {n: d for n, d in opened[session].items() if n not in started[session]}
        invoked.update(started[session].keys())
        read.update(seen.keys())
        for name, day in [*started[session].items(), *seen.items()]:
            last[name] = max(last.get(name, ""), day)
    notes = [f"{len(sessions)} sessions read; subagents count with their parent"]
    if reviews:
        notes.append(f"{len(reviews)} sessions opened more than {AUDIT_READS} skills: their openings are left out as reviews")
    if unread:
        notes.append(f"{unread} files unreadable (is zstd installed?)")
    return invoked, read, last, notes


def from_script(d):
    """T3 Code runs Claude Code through its SDK, but a person types there."""
    return d.get("promptSource") == "sdk" and d.get("entrypoint") != "t3-code"


def typed_text(line, agent):
    """(message id, day, text) when the line is something the user typed."""
    try:
        d = json.loads(line)
    except ValueError:
        return None
    if not isinstance(d, dict):
        return None
    if agent == "claude":
        if d.get("type") != "user" or d.get("isMeta") or from_script(d) or not isinstance(d.get("message"), dict):
            return None
        text = d["message"].get("content")
        if isinstance(text, list):
            text = "\n".join(b.get("text", "") for b in text if isinstance(b, dict) and b.get("type") == "text")
    else:
        payload = d.get("payload") or {}
        if payload.get("role") != "user":
            return None
        text = "\n".join(t for t in codex_texts(payload) if not t.startswith(AGENT_MESSAGES))
    text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text or "", flags=re.S).strip()
    if not text or text.startswith(AGENT_MESSAGES):
        return None
    when = str(d.get("timestamp", ""))
    return d.get("uuid") or (d.get("payload") or {}).get("id") or (when, text), when[:10], text


def save_prompts(out, since):
    try:  # a new file only: never overwrite one, follow a link or inherit its permissions
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except OSError as e:
        sys.exit(f"Cannot create {out}: {e.strerror}. Name a new file in an existing folder.")
    seen, sessions = set(), set()
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        for f, agent in session_files(since):
            lines = read_lines(f) or []
            session, parent = session_of(f, agent, lines)
            if parent:
                continue
            for line in lines:
                found = typed_text(line, agent)
                if not found:
                    continue
                key, day, text = found
                # A resumed session copies its history, with the same message ids.
                if key not in seen and (not since or day >= since):
                    seen.add(key)
                    sessions.add(session)
                    fh.write(json.dumps({"day": day, "session": session, "text": text}, ensure_ascii=False) + "\n")
    print(f"{len(seen)} prompts from {len(sessions)} sessions saved to {out}. It is private: delete it when you finish.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--skills", nargs="+", default=[], help="skills folders or repos to inventory")
    p.add_argument("--sessions", action="store_true", help="also count uses in local Claude Code and Codex logs")
    p.add_argument("--since", default="", help="ignore uses before YYYY-MM-DD")
    p.add_argument("--alias", nargs="*", default=[], metavar="OLD=NEW", help="count a renamed skill under its new name")
    p.add_argument("--prompts", metavar="FILE", help="save what the user typed to a new file, one JSON per line, and exit")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        if a.since:
            a.since = datetime.strptime(a.since, "%Y-%m-%d").date().isoformat()
    except ValueError:
        p.error("--since takes YYYY-MM-DD")
    if a.prompts:
        save_prompts(Path(a.prompts).expanduser(), a.since)
        return
    if not a.skills:
        p.error("give --skills or --prompts")
    if any("=" not in pair for pair in a.alias):
        p.error("--alias takes OLD=NEW")
    roots = [Path(s).expanduser() for s in a.skills]
    for r in roots:
        if not r.is_dir():
            sys.exit(f"Not a folder: {r}")
    found, broken = find_skills(roots)
    skills = sorted(found.values(), key=lambda s: s["path"])
    for name, times in Counter(s["name"] for s in skills).items():
        if times > 1:
            for s in skills:
                if s["name"] == name:
                    s["problems"].append(f"{times} skills share this name")
    notes = []
    if a.sessions:
        invoked, read, last, notes = count_uses(a.since, dict(pair.split("=", 1) for pair in a.alias))
        for s in skills:
            s["invoked"], s["opened"], s["last_used"] = invoked[s["name"]], read[s["name"]], last.get(s["name"], "")
    if a.json:
        print(json.dumps({"skills": skills, "broken_links": broken, "notes": notes}, indent=2, ensure_ascii=False))
        return
    real_roots = [os.path.realpath(r) for r in roots]
    print("| Skill | Invoked by | Lines |" + (" Invoked | Opened | Last seen |" if a.sessions else "") + " Problems | Path |")
    print("|---|---|---|" + ("---|---|---|" if a.sessions else "") + "---|---|")
    for s in skills:
        used = f" {s['invoked']} | {s['opened']} | {s['last_used'] or '—'} |" if a.sessions else ""
        path = next((os.path.relpath(s["path"], r) for r in real_roots if s["path"].startswith(r + os.sep)),
                    s["path"].replace(str(HOME), "~", 1))
        print(f"| {s['name']} | {s['invoked_by']} | {s['lines']} |{used} {'; '.join(s['problems']) or '—'} | {path} |")
    always = sum(s["description_chars"] for s in skills if s["invoked_by"] != "user")
    print(f"\n{len(skills)} skills. Descriptions loaded on every turn: {always} characters.")
    for b in broken:
        print(f"Broken link: {b}")
    for n in notes:
        print(n)


if __name__ == "__main__":
    main()
