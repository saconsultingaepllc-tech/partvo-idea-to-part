"""Run with python3 -m unittest discover -s tests in the repository root."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

from scripts.package import FILES, ROOT, build


def run(name, *args):
    return subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / name), *args],
                          text=True, capture_output=True, timeout=5, check=False)


class Measurements(unittest.TestCase):
    def check(self, args, code, expect=""):
        result = run("hole_spacing.py", *args.split())
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertIn(expect, result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_outside(self):
        self.check("--outside 74 --diameters 4 4 --unit mm", 0, "Center spacing = 70 mm")
        self.check("--outside 75 --diameters 4 6 --unit mm", 0, "Inside gap = 65 mm")

    def test_inside(self):
        self.check("--inside 65 --diameters 4 6 --unit mm", 0, "Center spacing = 70 mm")
        self.check("--inside 65 --diameters 6 4 --unit mm", 0, "Outside span = 75 mm")

    def test_inches(self):
        self.check("--outside 3.25 --diameters .25 0.25 --unit in", 0, "3 in (76.2 mm)")

    def test_tolerance(self):
        args = "--inside 65 --diameters 4 6 --unit mm --target 70.1 --tolerance "
        self.check(args + "0.1", 0, "Within the supplied tolerance")
        self.check(args + "0.099999999", 1, "Outside the supplied tolerance")
        self.check("--inside 65 --diameters 4 6 --unit mm --target 70 --tolerance 0", 0)

    def test_invalid(self):
        for gap in ("-2", "0", "infinity", "NaN", "9e8", "4mm"):
            self.check("--inside " + gap + " --diameters 4 6 --unit mm", 2)
        for args in ("--outside 10", "--outside 9", "--inside 10 --outside 20",
                     "--inside 15 --target 4", "--inside 15 --tolerance .5",
                     "--inside 15 --target 5 --tolerance 1"):
            self.check(args + " --diameters 4 6 --unit mm", 2)
        self.check("--inside 10 --diameters 0 4 --unit mm", 2)
        self.check("--inside 10 --diameters 4 4", 2)


class Package(unittest.TestCase):
    def test_reproducible(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d, "skill.zip")
            self.assertEqual(build(path), build(Path(d, "copy.zip")))
            with self.assertRaises(FileExistsError):
                build(path)
            with ZipFile(path) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(len(archive.namelist()), len(FILES))
                for file in FILES:
                    self.assertEqual(archive.read("skills/partvo-idea-to-part/" + file),
                                     (ROOT / file).read_bytes())

    def test_not_any_zip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d, "different.zip")
            build(path)
            result = run("check_sample.py", path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("File changed", result.stderr)

    def test_documented_terms_and_links(self):
        for file in FILES:
            if not file.endswith(".md"):
                continue
            page = (ROOT / file).read_text()
            if file in ["README.md", "SKILL.md"]:
                for term in ("$3 in the first month", "$10 per month until canceled",
                             "10 million credits", "expire at renewal", "https://partvo.com/pricing"):
                    self.assertIn(term, page)
            self.assertNotIn("$2.50", page)
            for href in re.findall(r"\]\(([^)]+)\)", page):
                if href.startswith("https://"):
                    continue
                target = (ROOT / file).parent / href
                self.assertIn(str(target.resolve().relative_to(ROOT)), FILES, "Missing " + href)


if __name__ == "__main__":
    unittest.main()
