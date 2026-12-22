import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"


class SkillCollectionTest(unittest.TestCase):
    def test_collection_contains_expected_skills(self):
        names = {path.name for path in SKILLS.iterdir() if path.is_dir()}
        self.assertTrue({"prompt-optimiser", "help-me-code", "devils-advocate", "socratic-tutor"} <= names)

    def test_each_skill_has_valid_metadata_and_is_documented(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for folder in sorted(path for path in SKILLS.iterdir() if path.is_dir()):
            with self.subTest(skill=folder.name):
                entry = folder / "SKILL.md"
                text = entry.read_text(encoding="utf-8")
                match = re.fullmatch(
                    r'---\nname: ([a-z0-9-]+|"[a-z0-9-]+")\ndescription: ("[^\n]+")\n---\n(.+)',
                    text, re.S,
                )
                self.assertIsNotNone(match)
                self.assertEqual(match[1].strip('"'), folder.name)
                self.assertTrue(0 < len(json.loads(match[2])) <= 1024)
                self.assertTrue(match[3].strip())
                self.assertIn(f"({entry.relative_to(ROOT).as_posix()})", readme)
                self.assertTrue((ROOT / "tests" / f"{folder.name}.md").is_file())
