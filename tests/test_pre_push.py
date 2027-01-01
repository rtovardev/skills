import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / ".betterleaks.toml"
HOOKS = ROOT / ".githooks"
# Built in pieces, so this file can be pushed through the hook it tests.
TOKEN = "ghp_" + "x7Kq2mVw9LrT4bNz8YcP1sHd6JfG3aEu5RtQ"
PRIVATE_PATH = "/home/" + "maria/notes.md"
SESSION = "https://claude.ai/code/" + "session_0example"


class PrePushCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.remote = Path(tmp.name) / "remote.git"
        self.repo = Path(tmp.name) / "repo"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
                        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
                        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
        self.git("init", "-q", "--bare", str(self.remote), cwd=tmp.name)
        self.git("init", "-q", "-b", "main", str(self.repo), cwd=tmp.name)
        self.git("config", "core.hooksPath", str(HOOKS))
        self.git("remote", "add", "origin", str(self.remote))
        shutil.copy(CONFIG, self.repo)
        self.commit("docs: start", "Clean text.\n")

    def git(self, *args, cwd=None, check=True):
        return subprocess.run(["git", *args], cwd=cwd or self.repo, env=self.env, check=check,
                              capture_output=True, text=True)

    def commit(self, message, text, cwd=None):
        (Path(cwd or self.repo) / "note.md").write_text(text)
        self.git("add", "-A", cwd=cwd)
        self.git("commit", "-q", "-m", message, cwd=cwd)

    def push(self, branch="main", cwd=None):
        return self.git("push", "origin", branch, cwd=cwd, check=False)


class MissingToolTests(PrePushCase):
    def test_stops_when_betterleaks_is_missing(self):
        tools = self.repo.parent / "bin"
        tools.mkdir()
        for tool in ("git", "sh"):
            (tools / tool).symlink_to(shutil.which(tool))
        self.env["PATH"] = str(tools)
        result = self.push()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("betterleaks is missing", result.stderr)


@unittest.skipUnless(shutil.which("betterleaks"), "needs betterleaks: pipx install betterleaks-cli==2.0.3")
class ScanTests(PrePushCase):
    def assertStopped(self, result, rule):
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(rule, result.stdout + result.stderr)

    def test_rules_match_their_examples(self):
        result = subprocess.run(["betterleaks", "config", "check", str(CONFIG)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_clean_commits_are_pushed(self):
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_stops_a_path_a_later_commit_removed(self):
        self.commit("docs: add", f"See {PRIVATE_PATH}\n")
        self.commit("docs: remove", "See notes.md\n")
        self.assertStopped(self.push(), "local-path")

    def test_stops_a_link_in_a_commit_message(self):
        self.commit(f"docs: add\n\nClaude-Session: {SESSION}", "Text.\n")
        self.assertStopped(self.push(), "private-link")

    def test_stops_a_key_without_printing_it(self):
        self.commit("docs: add", f"token = {TOKEN}\n")
        result = self.push()
        self.assertStopped(result, "github-pat")
        self.assertNotIn(TOKEN, result.stdout + result.stderr)

    def test_an_allow_comment_does_not_hide_a_finding(self):
        self.commit("docs: add", f"See {PRIVATE_PATH} betterleaks:allow\n")
        self.assertStopped(self.push(), "local-path")

    def test_checks_only_what_the_remote_lacks(self):
        self.commit("docs: old", f"See {PRIVATE_PATH}\n")
        self.git("push", "--no-verify", "origin", "main")
        self.commit("docs: new", "See notes.md\n")
        # The diff of the new commit removes the path; removed lines do not count.
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_works_from_a_linked_worktree(self):
        tree = self.repo.parent / "tree"
        self.git("worktree", "add", "-q", "-b", "other", str(tree))
        self.commit("docs: add", f"See {PRIVATE_PATH}\n", cwd=tree)
        self.assertStopped(self.push("other", cwd=tree), "local-path")

    def test_a_branch_without_rules_uses_the_ones_next_to_the_hook(self):
        (self.repo / ".betterleaks.toml").unlink()
        self.commit("docs: add", f"See {PRIVATE_PATH}\n")
        self.assertStopped(self.push(), "local-path")

    def test_stops_a_tag_message_on_a_pushed_commit(self):
        self.push()
        self.git("tag", "-a", "v1", "-m", f"See {PRIVATE_PATH}")
        self.assertStopped(self.push("v1"), "local-path")

    def test_stops_a_private_folder_name(self):
        folder = self.repo / "projects" / ("-home-" + "maria-shop")
        folder.mkdir(parents=True)
        (folder / "a.md").write_text("Clean text.\n")
        self.commit("docs: add", "Text.\n")
        self.assertStopped(self.push(), "local-path")

    def test_removing_a_private_folder_is_allowed(self):
        folder = self.repo / "projects" / ("-home-" + "maria-shop")
        folder.mkdir(parents=True)
        (folder / "a.md").write_text("Clean text.\n")
        self.commit("docs: add", "Text.\n")
        self.git("push", "--no-verify", "origin", "main")
        self.assertEqual(self.push("main:same").returncode, 0)
        shutil.rmtree(folder)
        self.commit("docs: remove", "Text.\n")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_deleting_a_remote_branch_is_allowed(self):
        self.push("main:old")
        self.assertEqual(self.push(":old").returncode, 0)


if __name__ == "__main__":
    unittest.main()
