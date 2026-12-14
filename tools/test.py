"""Exercise packaging and the offline checker with disposable synthetic fixtures."""
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

import build


class ReleaseTests(unittest.TestCase):
    def test_outputs(self):
        for name, data in build.render().items():
            self.assertEqual((build.ROOT / name).read_bytes(), data)
        with zipfile.ZipFile(build.ROOT / "apple-app-delivery.zip") as bundle:
            self.assertIsNone(bundle.testzip())
            self.assertEqual(len(bundle.namelist()), len(build.FILES))
            for name in build.FILES:
                self.assertEqual(bundle.read("apple-app-delivery/" + name),
                                 (build.SKILL / name).read_bytes())
        guide = (build.ROOT / "AppFactory.md").read_text(encoding="utf-8")
        for name in build.SECTIONS:
            heading = (build.SKILL / name).read_text(encoding="utf-8").splitlines()[0]
            self.assertIn("\n#" + heading + "\n", guide)
        self.assertNotRegex(guide, r"\]\((references|assets)/")
        headings = {title.lower().replace(" ", "-") for title in re.findall(r"^## (.*)$", guide, re.M)}
        for anchor in re.findall(r"\]\(#([^)]+)\)", guide):
            self.assertIn(anchor, headings)
        for label in ("Base44", "OpenAI Sites", "How-to", "Support", "Privacy", "seven answers"):
            self.assertIn(label, guide)

    def test_links(self):
        for path in [build.ROOT / "README.md", *build.SKILL.rglob("*.md")]:
            for url in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if not url.startswith(("https://", "#")):
                    self.assertTrue((path.parent / url).is_file(), f"{path}: {url}")

    def test_checker(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            def run(action):
                return subprocess.run([sys.executable, str(build.SKILL / "scripts/evidence.py"),
                                       action, str(folder)], capture_output=True, text=True)
            self.assertEqual(run("init").returncode, 0)
            self.assertNotEqual(run("init").returncode, 0)
            self.assertNotEqual(run("check").returncode, 0)
            manifest = folder / "evidence.json"
            data = json.loads(manifest.read_text())
            data.update(app="Sample", build="4", version="1.0", device_os="Test device")
            for key in data["urls"]:
                data["urls"][key] = "https://example.org/" + key
            data["urls"]["how_to"] = "https://example.org/support/#guide"
            for number, step in enumerate(data["steps"]):
                step.update(source=f"test {number}", image=f"{number}.png", action="Tap",
                            result="Visible", alt="Sample state")
                # File signatures only. The helper cannot certify genuine media.
                (folder / step["image"]).write_bytes(b"\x89PNG\r\n\x1a\n" + bytes([number]))
            (folder / data["movie"]).write_bytes(b"0000ftypisom")
            (folder / data["notes"]).write_text("Synthetic notes")
            data["checks"] = dict.fromkeys(data["checks"], True)
            def check(ok):
                manifest.write_text(json.dumps(data))
                result = run("check")
                self.assertEqual(result.returncode == 0, ok, result.stderr)
            for host in ("Base44", "OpenAI Sites", "Existing host"):
                data["platform"] = host
                check(True)
            data["platform"] = "Other host"
            check(False)
            data["host_name"] = "Sample provider"
            check(True)
            for obj, key, value in [
                (data, "platform", ""), (data, "steps", []), (data, "movie", "missing.mp4"),
                (data["urls"], "privacy", data["urls"]["home"]),
                (data["urls"], "support", "http://example.org"),
                (data["steps"][0], "image", "1.png"), (data["steps"][0], "image", "../outside"),
                (data["steps"][1], "alt", ""), (data["checks"], "contact_tested", False)
            ]:
                previous = obj[key]
                obj[key] = value
                check(False)
                obj[key] = previous


if __name__ == "__main__":
    unittest.main(verbosity=2)
