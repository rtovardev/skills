import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/productivity/tend-skills/scripts/skill_audit.py"


def codex_meta(session, parent=None, source="vscode"):
    if parent:
        source = {"subagent": {"thread_spawn": {"parent_thread_id": parent}}}
    return {"type": "session_meta", "payload": {"id": session, "source": source}}


def codex_user(text, message):
    return {"type": "response_item", "payload": {"type": "message", "role": "user", "id": message,
                                                 "content": [{"type": "input_text", "text": text}]}}


CODEX_OPEN = {"type": "response_item", "payload": {"type": "function_call", "arguments": "cat /x/beta/SKILL.md"}}


class SkillAuditTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.skill("alpha", "Does alpha. Use when alpha.")
        self.skill("beta", "Does beta. Use when beta.", "See `references/gone.md`.\n")

    def skill(self, name, description, body=""):
        folder = self.home / "set" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {description}\n---\n{body}")

    def log(self, path, *rows):
        target = self.home / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(json.dumps({"timestamp": "2026-01-02T10:00:00Z", **r}) for r in rows))

    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                              env={**os.environ, "HOME": str(self.home)})

    def audit(self, *args):
        result = self.run_script("--skills", self.home / "set", "--sessions", "--json", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return {s["name"]: s for s in json.loads(result.stdout)["skills"]}

    def prompts(self):
        out = self.home / "prompts.jsonl"
        self.assertEqual(self.run_script("--prompts", out).returncode, 0)
        return [json.loads(line)["text"] for line in out.read_text().splitlines()]

    def test_reports_missing_files(self):
        self.assertEqual(self.audit()["beta"]["problems"], ["missing file references/gone.md"])

    def test_codex_subagents_count_with_the_session_that_started_them(self):
        self.log(".codex/sessions/a.jsonl", codex_meta("A"), codex_user("use $alpha", "1"), CODEX_OPEN)
        self.log(".codex/sessions/b.jsonl", codex_meta("B", "A"), codex_user("from the parent", "2"), CODEX_OPEN)
        self.log(".codex/sessions/c.jsonl", codex_meta("C", "B"), CODEX_OPEN)
        skills = self.audit()
        self.assertEqual((skills["alpha"]["invoked"], skills["beta"]["opened"]), (1, 1))
        self.assertEqual(self.prompts(), ["use $alpha"])

    def test_claude_skill_calls_and_automated_prompts(self):
        call = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Skill", "input": {"skill": "plugin:alpha"}}]}}
        self.log(".claude/projects/p/s.jsonl",
                 {"type": "user", "uuid": "1", "message": {"content": "tidy up"}},
                 {"type": "user", "uuid": "2", "promptSource": "sdk", "message": {"content": "automated"}}, call)
        self.assertEqual(self.audit()["alpha"]["invoked"], 1)
        self.assertEqual(self.prompts(), ["tidy up"])

    def test_since_skips_files_last_written_before_that_day(self):
        call = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Skill", "input": {"skill": "alpha"}}]}}
        day = datetime(2026, 1, 2, tzinfo=timezone.utc).timestamp()
        # Both hold a use from that day, so only the file date can leave one out.
        for name, written in (("before", day - 1), ("after", day)):
            self.log(f".claude/projects/p/{name}.jsonl", call)
            os.utime(self.home / f".claude/projects/p/{name}.jsonl", (written, written))
        self.assertEqual(self.audit()["alpha"]["invoked"], 2)
        self.assertEqual(self.audit("--since", "2026-01-02")["alpha"]["invoked"], 1)
        self.assertNotEqual(self.run_script("--skills", self.home / "set", "--since", "yesterday").returncode, 0)

    def test_prompts_typed_in_t3_code_count(self):
        def sdk(message, entrypoint, text):
            return {"type": "user", "uuid": message, "promptSource": "sdk", "entrypoint": entrypoint,
                    "message": {"content": text}}
        self.log(".claude/projects/p/s.jsonl", sdk("1", "t3-code", "tidy up"), sdk("2", "sdk-cli", "automated"),
                 sdk("3", "t3-code", "[T3 Code: message from another thread]"))
        self.assertEqual(self.prompts(), ["tidy up"])

    def test_prompts_never_touch_an_existing_file_or_link(self):
        kept = self.home / "kept"
        kept.write_text("mine")
        link = self.home / "link"
        link.symlink_to(kept)
        for target in (kept, link):
            self.assertNotEqual(self.run_script("--prompts", target).returncode, 0)
        self.assertEqual(kept.read_text(), "mine")

    def test_prompts_are_private(self):
        self.prompts()
        self.assertEqual((self.home / "prompts.jsonl").stat().st_mode & 0o777, 0o600)


class RepoTests(unittest.TestCase):
    def test_promoted_skills_are_listed_everywhere(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        readme = (ROOT / "README.md").read_text()
        promoted = sorted(p.parent.relative_to(ROOT).as_posix() for domain in ("wiki", "productivity", "git")
                          for p in (ROOT / "skills" / domain).glob("*/SKILL.md"))
        self.assertEqual(sorted(s.removeprefix("./") for s in plugin["skills"]), promoted)
        self.assertEqual(marketplace["plugins"][0]["version"], plugin["version"])
        for path in promoted:
            self.assertIn(f"({path}/SKILL.md)", readme)

    def test_no_problems_in_our_own_skills(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--skills", str(ROOT / "skills"), "--json"],
                                capture_output=True, text=True, check=True)
        self.assertEqual([s["problems"] for s in json.loads(result.stdout)["skills"] if s["problems"]], [])


if __name__ == "__main__":
    unittest.main()
