"""Run from the repository root with python3 -B -m unittest discover -s tests."""
import contextlib
import io
import itertools
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "skills/game-improvement-essence-skill"
COMPARE = PACK / "scripts/compare_runs.py"
summarize = runpy.run_path(str(COMPARE))["summarize"]
HEADER = "version,case,policy,score,success\n"


class RunComparison(unittest.TestCase):
    def test_same_score_changed_goal(self):
        rows = "old,1,always,3,1\nnew,1,always,3,0\n"
        diff = summarize(io.StringIO(HEADER + rows), "old")["new"]["always"]
        self.assertEqual(diff["mean_delta"], 0)
        self.assertEqual(diff["lower_score_cases"], [])
        self.assertEqual(diff["lost_success_cases"], ["1"])

    def test_variance_ties_and_matched_cases(self):
        csv = HEADER + """old,a,A,3,1
old,b,A,5,1
old,a,B,4,1
old,b,B,1,0
new,b,A,2,0
new,a,A,4,1
new,b,B,2,0
new,a,B,4,1
"""
        result = summarize(io.StringIO(csv), "old")
        self.assertEqual(result["old"]["B"]["best_including_ties"], 1)
        a = result["new"]["A"]
        self.assertEqual(a["mean"], 3)
        self.assertEqual(a["population_variance"], 1)
        self.assertEqual(a["mean_delta"], -1)
        self.assertEqual(a["delta_population_variance"], 4)
        self.assertEqual(a["best_including_ties"], 2)
        self.assertEqual(a["lower_score_cases"], ["b"])

    def test_bad_comparisons(self):
        rows = "a,1,P,2,1\nb,1,P,2,1\n"
        for data in ("", "a,1,P,2,1\n", rows + rows, rows + "b,1,Q,2,1\n",
                     rows + "a,2,Q,2,1\nb,2,Q,2,1\n", rows.replace("2,1", "nan,1"),
                     rows.replace("2,1", "inf,1"), rows.replace("P,2", ",2"),
                     rows.replace("2,1", "2,2"), rows.replace("P,2", "P,1,2")):
            with self.subTest(data=data), self.assertRaises(ValueError):
                summarize(io.StringIO(HEADER + data), "a")
        with self.assertRaises(ValueError):
            summarize(io.StringIO(HEADER + rows), "missing")

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "runs.csv"
            args = [sys.executable, str(COMPARE), str(path), "--baseline", "原版"]
            path.write_text(HEADER + "原版,1,帆,10,1\n試作,1,帆,12,1\n", encoding="utf-8-sig")
            output = subprocess.check_output(args, text=True)
            self.assertEqual(json.loads(output)["試作"]["帆"]["mean_delta"], 2)
            path.write_text(HEADER, encoding="utf-8")
            self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)

    def test_threshold_does_not_create_depth(self):
        """Whole input grid, then a one-cue policy against its true ceiling."""
        run = runpy.run_path(str(ROOT / "tests/fixtures/ferry/ferry.py"))["run"]
        skies = sorted(set(itertools.permutations("東東東西西西")))
        self.assertEqual(len(skies), 20)
        rows = [HEADER]
        for sky in skies:
            scores = {}
            for moves in itertools.product("sb", repeat=6):
                keys = iter(moves)
                with contextlib.redirect_stdout(io.StringIO()):
                    scores[moves] = run(sky, lambda _: next(keys))
            simple = tuple("b" if wind == "西" else "s" for wind in sky)
            for version, cutoff in [("base", 14), ("threshold", 18)]:
                for moves, score in scores.items():
                    rows.append(f"{version},{''.join(sky)},{''.join(moves)},{score},{int(score >= cutoff)}\n")
            self.assertEqual(scores[simple], max(scores.values()))
        result = summarize(io.StringIO("".join(rows)), "base")
        self.assertEqual(sum(p["successes"] for p in result["base"].values()), 1280)
        self.assertEqual(sum(p["successes"] for p in result["threshold"].values()), 500)
        self.assertTrue(all(p["delta_population_variance"] == p["mean_delta"] == 0
                            for p in result["threshold"].values()))


class Package(unittest.TestCase):
    def test_links_in_installed_pack(self):
        seen = set()
        pending = [PACK / "SKILL.md"]
        while pending:
            path = pending.pop()
            if path in seen:
                continue
            seen.add(path)
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith("https://"):
                    continue
                target = (path.parent / link).resolve()
                self.assertIn(PACK, target.parents)
                self.assertTrue(target.is_file(), link)
                if target.suffix == ".md":
                    pending.append(target)
        self.assertEqual(seen, set(PACK.rglob("*.md")))

    def test_mechanics_reverse_index(self):
        refs = PACK / "references"
        essence = (refs / "02-design-essence.md").read_text(encoding="utf-8")
        examples = (refs / "03-game-mechanics.md").read_text(encoding="utf-8")
        index = re.findall(r"- 具体例 (.*?)。", essence)
        records = re.findall(r"- 本質：(.*)", examples)
        self.assertEqual((len(index), len(records)), (6, 20))
        forward = {(n, int(i)) for n, ids in enumerate(index, 1) for i in ids.split("・")}
        reverse = {(int(n), i) for i, ids in enumerate(records, 1)
                   for n in re.findall(r"(?:^|／)(\d) ", ids)}
        self.assertEqual(forward, reverse)


if __name__ == "__main__":
    unittest.main()
