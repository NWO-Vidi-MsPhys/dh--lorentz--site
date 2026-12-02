"""Tests of scripts/copy_page.py, on small made-up READMEs."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import copy_page  # noqa: E402

README = """# Find the things

## The data

Each split is a folder.

A page:
- `id`: its number;
- `things`: the things on the page. Each has:
  - `boxes`: where it is,
    drawn by hand;
  - `text`: its text.

## Loading

```python
items = [
  - 1,
]
```
"""


class FixLists(unittest.TestCase):
    def test_blank_line_before_a_list_after_a_paragraph(self):
        lines = copy_page.fix_lists(["A page:", "- one", "- two"])
        self.assertEqual(lines, ["A page:", "", "- one", "- two"])

    def test_no_second_blank_line(self):
        self.assertEqual(copy_page.fix_lists(["A page:", "", "- one"]), ["A page:", "", "- one"])

    def test_nested_items_indented_by_four(self):
        lines = copy_page.fix_lists(["- one:", "  - a,", "    more of a;", "  - b."])
        self.assertEqual(lines, ["- one:", "    - a,", "    more of a;", "    - b."])

    def test_nested_items_already_by_four_are_kept(self):
        lines = ["- one:", "    - a;", "    - b."]
        self.assertEqual(copy_page.fix_lists(lines), lines)

    def test_code_block_in_a_numbered_item_indented_by_four(self):
        lines = copy_page.fix_lists(["1. Make one:", "   ```", "   ssh-keygen", "   ```", "2. Send it."])
        self.assertEqual(lines, ["1. Make one:", "    ```", "    ssh-keygen", "    ```", "2. Send it."])

    def test_code_blocks_left_alone(self):
        lines = ["Some code:", "", "```", "x = [", "  - 1,", "]", "```"]
        self.assertEqual(copy_page.fix_lists(lines), lines)

    def test_a_list_after_a_list_item_continuation(self):
        lines = ["- one,", "  continued", "- two"]
        self.assertEqual(copy_page.fix_lists(lines), lines)


class TableCode(unittest.TestCase):
    def test_escaped_pipe_in_a_table_code_span(self):
        lines = copy_page.unescape_table_code(["| a | `ls \\| sort` |"])
        self.assertEqual(lines, ["| a | `ls | sort` |"])

    def test_escaped_pipe_outside_tables_kept(self):
        lines = ["`ls \\| sort`", "| a \\| b |"]
        self.assertEqual(copy_page.unescape_table_code(lines), lines)


class Note(unittest.TestCase):
    def test_note_after_the_title(self):
        lines = copy_page.insert_note(["# Title", "", "Text."], "!!! info\n    A note.\n")
        self.assertEqual(lines, ["# Title", "", "!!! info", "    A note.", "", "Text."])

    def test_note_on_top_without_a_title(self):
        lines = copy_page.insert_note(["Text."], "A note.")
        self.assertEqual(lines, ["A note.", "", "Text."])


class Figure(unittest.TestCase):
    def test_figure_before_the_page_description(self):
        lines = copy_page.insert_figure(["## The data", "", "Folders.", "", "A page:", "- `id`"], "FIGURE")
        self.assertEqual(lines, ["## The data", "", "Folders.", "", "FIGURE", "", "A page:", "- `id`"])

    def test_figure_at_the_end_of_the_data_section(self):
        lines = ["## The data", "", "Folders.", "", "## Loading", "Code."]
        with self.assertLogs("copy_page", "WARNING"):
            out = copy_page.insert_figure(lines, "FIGURE")
        self.assertEqual(out, ["## The data", "", "Folders.", "", "FIGURE", "", "## Loading", "Code."])

    def test_figure_at_the_end_of_a_section_called_data(self):
        lines = ["## Data", "", "Folders.", "", "## Loading", "Code."]
        with self.assertLogs("copy_page", "WARNING"):
            out = copy_page.insert_figure(lines, "FIGURE")
        self.assertEqual(out, ["## Data", "", "Folders.", "", "FIGURE", "", "## Loading", "Code."])

    def test_figure_before_another_line(self):
        lines = ["## Data", "", "An item:", "- `id`", "", "A page:", "- `id`"]
        out = copy_page.insert_figure(lines, "FIGURE", "An item:")
        self.assertEqual(out, ["## Data", "", "FIGURE", "", "An item:", "- `id`", "", "A page:", "- `id`"])

    def test_no_place_for_the_figure(self):
        with self.assertRaises(ValueError):
            copy_page.insert_figure(["# Title", "Text."], "FIGURE")

    def test_figure_markdown(self):
        markdown = copy_page.figure_markdown("../assets/page.svg", "A page")
        self.assertIn("[![A page](../assets/page.svg)](../assets/page.svg)", markdown)
        self.assertIn("<figcaption>A page</figcaption>", markdown)

    def test_figure_caption_apart_from_the_description(self):
        markdown = copy_page.figure_markdown("page.svg", "A page", "Credits")
        self.assertIn("![A page](page.svg)", markdown)
        self.assertIn("<figcaption>Credits</figcaption>", markdown)


class CopyPage(unittest.TestCase):
    def test_whole_readme(self):
        page = copy_page.copy_page(README, note="NOTE", figure="FIGURE")
        lines = page.splitlines()
        self.assertEqual(lines[:4], ["# Find the things", "", "NOTE", ""])
        self.assertLess(lines.index("FIGURE"), lines.index("A page:"))
        self.assertEqual(lines[lines.index("A page:") + 1], "")
        self.assertIn("    - `boxes`: where it is,", lines)
        self.assertIn("  - 1,", lines)
        self.assertTrue(page.endswith("```\n"))

    def test_a_valid_readme_unchanged(self):
        text = "# Title\n\nText:\n\n- one\n    - nested\n\n| a | b |\n|---|---|\n| `x` | y |\n"
        self.assertEqual(copy_page.copy_page(text), text)


class Main(unittest.TestCase):
    def test_writes_the_page_with_a_relative_figure(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "docs" / "assets").mkdir(parents=True)
            (root / "docs" / "assets" / "page.svg").write_text("<svg/>")
            (root / "README.md").write_text(README)
            (root / "note.md").write_text("NOTE\n")
            target = root / "docs" / "tasks" / "things.md"
            code = copy_page.main([
                str(root / "README.md"), str(target), "--note", str(root / "note.md"),
                "--figure", "assets/page.svg", "--figure-alt", "A page", "--docs", str(root / "docs"),
            ])
            self.assertEqual(code, 0)
            page = target.read_text()
            self.assertIn("![A page](../assets/page.svg)", page)
            self.assertIn("NOTE", page)

    def test_puts_the_figure_before_the_line_asked_for(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "assets").mkdir()
            (root / "assets" / "page.svg").write_text("<svg/>")
            (root / "README.md").write_text(README)
            target = root / "things.md"
            code = copy_page.main([
                str(root / "README.md"), str(target), "--figure", "assets/page.svg", "--figure-alt", "A page",
                "--figure-before", "Each split", "--docs", str(root),
            ])
            self.assertEqual(code, 0)
            lines = target.read_text().splitlines()
            self.assertEqual(lines.index("Each split is a folder."), lines.index("</figure>") + 2)

    def test_refuses_a_missing_figure(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "README.md").write_text(README)
            with self.assertRaises(SystemExit):
                copy_page.main([str(root / "README.md"), str(root / "page.md"), "--figure", "assets/none.svg",
                                "--docs", str(root)])


if __name__ == "__main__":
    unittest.main()
