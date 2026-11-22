"""Windows-compatible Git checkout regression for imported snapshot byte fidelity.

The imported manifest measures raw upstream bytes. Git must not rewrite those
bytes on checkout even when a Windows-like core.autocrlf=true is configured.
"""
import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATTRIBUTES = ROOT / ".gitattributes"
VENDOR = "skills/softaworks/agent-toolkit"


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True, capture_output=True, text=True,
    )
    return result.stdout.strip()


class VendorCheckoutFidelityTests(unittest.TestCase):
    def test_exact_managed_file_bytes_with_windows_style_checkout(self):
        rules = ATTRIBUTES.read_bytes()
        self.assertIn(b"skills/softaworks/agent-toolkit/** -text", rules)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            git(root, "init", "-q")
            git(root, "config", "core.autocrlf", "true")
            git(root, "config", "user.name", "AOS fixture")
            git(root, "config", "user.email", "aos-fixture@example.invalid")
            (root / ".gitattributes").write_bytes(rules)

            fixtures = {
                f"{VENDOR}/LICENSE": b"MIT fixture\nSecond line\n",
                f"{VENDOR}/alpha/SKILL.md":
                    b"---\nname: alpha\ndescription: Test\n---\nBody\n",
                f"{VENDOR}/alpha/references/notes.md":
                    b"# Notes\nFirst\nSecond\n",
            }
            for name, body in fixtures.items():
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(body)
            owned = root / "skills/custom/handoff/SKILL.md"
            owned.parent.mkdir(parents=True, exist_ok=True)
            owned.write_bytes(b"---\nname: handoff\ndescription: Owner-authored\n---\nBody\n")

            git(root, "add", ".gitattributes", "skills")
            git(root, "commit", "-qm", "Synthetic vendor snapshot")
            for name in fixtures:
                self.assertEqual(
                    git(root, "check-attr", "text", "--", name),
                    f"{name}: text: unset",
                )
            self.assertEqual(
                git(root, "check-attr", "text", "--",
                    "skills/custom/handoff/SKILL.md"),
                "skills/custom/handoff/SKILL.md: text: unspecified",
            )

            for name in fixtures:
                (root / name).unlink()
            owned.unlink()
            git(root, "restore", "--source=HEAD", "--worktree", "skills")

            for name, original in fixtures.items():
                stored = (root / name).read_bytes()
                self.assertEqual(stored, original, name)
                self.assertEqual(
                    hashlib.sha256(stored).hexdigest(),
                    hashlib.sha256(original).hexdigest(),
                    name,
                )
            # Scope is limited to the external snapshot: AOS-owned files
            # are still governed by the platform's normal text conversion.
            self.assertIn(b"\r\n", owned.read_bytes())

    def test_no_global_binary_override(self):
        rules = ATTRIBUTES.read_text(encoding="utf-8")
        non_comment = [
            line.strip() for line in rules.splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        ]
        self.assertEqual(
            non_comment,
            ["skills/softaworks/agent-toolkit/** -text"],
        )


if __name__ == "__main__":
    unittest.main()
