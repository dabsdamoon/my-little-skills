"""check_manuscript.py behavior on small real files, run as a subprocess."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_manuscript.py"

BIB = """@inproceedings{vaswani2017attention,
  title = {Attention Is All You Need},
  year = {2017}
}
@article{lee2023routeformer,
  title = {RouteFormer},
  year = {2023}
}
@comment{ignored,}
"""

CITATIONS = """# Citation log

| key | status | sources checked | claim checked | note |
|---|---|---|---|---|
| vaswani2017attention | verified | Semantic Scholar, CrossRef | yes | |
| lee2023routeformer | unverified | Semantic Scholar | no | not found |
"""

LEDGER = """## Claims

| id | allowed wording | forbidden stronger wording | support | status |
|---|---|---|---|---|
| C1 | 0.09x reader attention FLOPs at N=64 | "10x cheaper overall" | E2 | supported |
| C2 | reduces hallucination | | plan.md | hypothesis |
"""

EXEMPLAR = "We ask a narrower question: can the reader decide, per question, how much to read?"


class CheckManuscript(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "refs.bib").write_text(BIB)
        (self.root / "citations.md").write_text(CITATIONS)
        (self.root / "ledger.md").write_text(LEDGER)
        (self.root / "exemplar.md").write_text(EXEMPLAR)

    def run_check(self, manuscript: str, *extra: str) -> subprocess.CompletedProcess:
        path = self.root / "intro.tex"
        path.write_text(manuscript)
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--manuscript", str(path), *extra],
            capture_output=True,
            text=True,
        )

    def full_args(self) -> list[str]:
        return [
            "--bib", str(self.root / "refs.bib"),
            "--citations", str(self.root / "citations.md"),
            "--ledger", str(self.root / "ledger.md"),
            "--exemplar", str(self.root / "exemplar.md"),
        ]

    def test_clean_draft_passes(self):
        result = self.run_check(
            "Attention cost grows with context length \\citep{vaswani2017attention}. % C1\n",
            *self.full_args(),
        )
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("0 errors, 0 warnings", result.stdout)

    def test_unverified_and_missing_citations_fail(self):
        result = self.run_check(
            "Routing was studied before \\citep[see][]{lee2023routeformer, smith2024}.\n",
            *self.full_args(),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("'lee2023routeformer' has status 'unverified'", result.stdout)
        self.assertIn("'smith2024' is not in the bibliography", result.stdout)
        self.assertIn("'smith2024' has no row in the citation log", result.stdout)

    def test_claim_tags_must_resolve_to_supported_claims(self):
        result = self.run_check(
            "It reduces hallucination. % C2\nIt is faster. <!-- C7 -->\n",
            *self.full_args(),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("claim C2 has status 'hypothesis'", result.stdout)
        self.assertIn("claim tag C7 is not in the ledger", result.stdout)

    def test_markers_and_exemplar_overlap_warn_without_failing(self):
        result = self.run_check(
            "Prior work [CITATION NEEDED: pruning methods].\n"
            "We ask a narrower question: can each token pick passages?\n",
            *self.full_args(),
        )
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("intro.tex:1: unresolved marker [CITATION NEEDED: pruning methods]", result.stdout)
        self.assertIn("intro.tex:2: shares 'we ask a narrower question can'", result.stdout)

    def test_unrecorded_provenance_warns_until_the_author_answers(self):
        (self.root / "ledger.md").write_text(
            LEDGER
            + "\n## Measures\n\n"
            "| id | measure or material | produced by | checked by |\n"
            "|---|---|---|---|\n"
            "| M1 | WER | scripts/score.py | no check needed |\n"
            "| M2 | error type labels | not recorded | Not recorded |\n"
        )
        result = self.run_check(
            "Errors were labeled by [AUTHOR INPUT NEEDED: who labeled the utterances].\n",
            *self.full_args(),
        )
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("unresolved marker [AUTHOR INPUT NEEDED: who labeled the utterances]", result.stdout)
        self.assertIn("ledger.md:13: row M2 has a 'not recorded' field", result.stdout)
        self.assertNotIn("row M1", result.stdout)
        self.assertIn("0 errors, 2 warnings", result.stdout)

    def test_paraphrase_and_comments_do_not_count_as_overlap(self):
        result = self.run_check(
            "Our question is whether each token can choose its passages.\n"
            "% We ask a narrower question: can the reader decide\n",
            "--exemplar", str(self.root / "exemplar.md"),
        )
        self.assertEqual(result.returncode, 0)
        self.assertNotIn("shares", result.stdout)

    def test_pandoc_citations_are_checked_and_emails_ignored(self):
        path = self.root / "intro.md"
        path.write_text("As shown [@vaswani2017attention; @ghost2020]. Contact a@b.org.\n")
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--manuscript", str(path), "--bib", str(self.root / "refs.bib")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("'ghost2020' is not in the bibliography", result.stdout)
        self.assertNotIn("b.org", result.stdout)
        self.assertIn("checked 2 cited keys", result.stdout)


if __name__ == "__main__":
    unittest.main()
