"""Tests of scripts/cite_page.py, on a small made-up page and bibliography. Those that run pandoc are skipped where
it isn't installed."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import cite_page  # noqa: E402

SOURCE = """# Find the things

Lines are read with a model [@alpha2024reading], as @alpha2024reading show.

## References
"""

BIBLIOGRAPHY = """@inproceedings{alpha2024reading,
  author = {Alpha, Anne and Béta, Bernard},
  title = {Reading the Lines},
  booktitle = {Proceedings of a Workshop},
  date = {2024},
  doi = {10.1000/example.1},
}
"""

HAS_PANDOC = shutil.which("pandoc") is not None


class MarkDivs(unittest.TestCase):
    def test_marks_a_div_with_attributes(self):
        text = cite_page.mark_divs('<div id="refs" class="references">\n\nText.\n\n</div>')
        self.assertEqual(text, '<div id="refs" class="references" markdown="1">\n\nText.\n\n</div>\n')

    def test_marks_a_bare_div(self):
        self.assertEqual(cite_page.mark_divs("<div>"), '<div markdown="1">\n')

    def test_leaves_a_marked_div_and_other_lines(self):
        text = '<div markdown="1">\nA <div> in a line.\n</div>\n'
        self.assertEqual(cite_page.mark_divs(text), text)


class Note(unittest.TestCase):
    def test_paths_relative_to_the_working_folder(self):
        note = cite_page.source_note(Path("references/models.md"), Path("docs/assets/models.bib"))
        self.assertEqual(
            note, "<!-- Written by scripts/cite_page.py from references/models.md and docs/assets/models.bib: edit those. -->"
        )

    def test_only_the_name_of_a_path_elsewhere(self):
        with tempfile.TemporaryDirectory() as folder:
            note = cite_page.source_note(Path(folder) / "page.md", Path(folder) / "refs.bib")
        self.assertIn("from page.md and refs.bib:", note)
        self.assertNotIn(folder, note)


class Command(unittest.TestCase):
    def test_formats_citations_and_stops_on_warnings(self):
        command = cite_page.pandoc_command(Path("page.md"), Path("refs.bib"))
        self.assertEqual(command[:2], ["pandoc", "page.md"])
        for option in ("markdown-smart", "--citeproc", "--fail-if-warnings", "link-citations=true", "gfm"):
            self.assertIn(option, command)
        self.assertEqual(command[command.index("--bibliography") + 1], "refs.bib")


@unittest.skipUnless(HAS_PANDOC, "pandoc isn't installed")
class WithPandoc(unittest.TestCase):
    def write(self, folder: Path, source: str = SOURCE) -> tuple[Path, Path]:
        (folder / "page.md").write_text(source, encoding="utf-8")
        (folder / "refs.bib").write_text(BIBLIOGRAPHY, encoding="utf-8")
        return folder / "page.md", folder / "refs.bib"

    def test_writes_linked_citations_and_clickable_references(self):
        with tempfile.TemporaryDirectory() as folder:
            source, bibliography = self.write(Path(folder))
            target = Path(folder) / "docs" / "page.md"
            self.assertEqual(cite_page.main([str(source), str(target), "--bibliography", str(bibliography)]), 0)
            page = target.read_text(encoding="utf-8")
        lines = page.splitlines()
        self.assertEqual(lines[0], "# Find the things")
        self.assertTrue(lines[2].startswith("<!-- Written by scripts/cite_page.py"))
        text = " ".join(page.split())
        self.assertIn("([Alpha and Béta 2024](#ref-alpha2024reading))", text)
        self.assertIn("Alpha and Béta ([2024](#ref-alpha2024reading)) show", text)
        self.assertIn('<div id="ref-alpha2024reading" class="csl-entry" markdown="1">', page)
        self.assertIn("<https://doi.org/10.1000/example.1>", page)

    def test_stops_on_a_missing_key(self):
        with tempfile.TemporaryDirectory() as folder:
            source, bibliography = self.write(Path(folder), "# Title\n\nAs shown [@nobody2020].\n")
            target = Path(folder) / "page.md.out"
            with self.assertLogs("cite_page", "ERROR"):
                code = cite_page.main([str(source), str(target), "--bibliography", str(bibliography)])
            self.assertEqual(code, 1)
            self.assertFalse(target.exists())


class Main(unittest.TestCase):
    def test_refuses_without_pandoc(self):
        with mock.patch.object(cite_page.shutil, "which", return_value=None), self.assertRaises(SystemExit):
            cite_page.main(["page.md", "out.md", "--bibliography", "refs.bib"])

    @unittest.skipUnless(HAS_PANDOC, "pandoc isn't installed")
    def test_refuses_a_missing_bibliography(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "page.md"
            source.write_text(SOURCE, encoding="utf-8")
            with self.assertRaises(SystemExit):
                cite_page.main([str(source), str(Path(folder) / "out.md"), "--bibliography", "none.bib"])


if __name__ == "__main__":
    unittest.main()
