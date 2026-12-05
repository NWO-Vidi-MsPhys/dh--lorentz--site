"""Write a page whose citations are formatted from a BibLaTeX file.

The page's source cites as pandoc does ([@key], [@key1; @key2, 12], @key for "Author (year)"). pandoc writes the
page with the author and year in the text, each linked to its entry in the references at the end of the page, where
DOIs and links are clickable. It stops on a key the bibliography lacks.

    python scripts/cite_page.py references/models.md docs/models.md --bibliography docs/assets/models.bib

pandoc puts the references in HTML <div> blocks. Python-Markdown, which MkDocs uses, renders the Markdown inside them
only when they carry markdown="1" (md_in_html), which is added here.
"""

import argparse
import logging
import re
import shutil
import subprocess
import sys
from pathlib import Path

from copy_page import insert_note

log = logging.getLogger("cite_page")

DIV = re.compile(r"^<div(?P<attributes> [^>]*)?>$")
COLUMNS = 120


def mark_divs(text: str) -> str:
    """markdown="1" on each <div> that opens on a line of its own, so that Python-Markdown renders what's inside."""
    lines = []
    for line in text.splitlines():
        match = DIV.match(line)
        if match and "markdown=" not in line:
            line = f'<div{match.group("attributes") or ""} markdown="1">'
        lines.append(line)
    return "\n".join(lines) + "\n"


def shown(path: Path) -> str:
    """A path as the note shows it: relative to the working folder, or just its name, never a machine's path."""
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.name


def source_note(source: Path, bibliography: Path) -> str:
    """A comment for whoever opens the written page: where its text comes from."""
    return f"<!-- Written by scripts/cite_page.py from {shown(source)} and {shown(bibliography)}: edit those. -->"


def pandoc_command(source: Path, bibliography: Path) -> list[str]:
    """pandoc, formatting the citations (Chicago author-date, its default) into GitHub-flavoured Markdown. Quotes and
    apostrophes stay as written, as on the site's other pages."""
    return [
        "pandoc", str(source), "--from", "markdown-smart", "--citeproc", "--bibliography", str(bibliography),
        "--metadata", "link-citations=true", "--to", "gfm", f"--columns={COLUMNS}", "--fail-if-warnings",
    ]


def cite_page(source: Path, bibliography: Path) -> str:
    """The page's Markdown, with its citations and references formatted."""
    result = subprocess.run(pandoc_command(source, bibliography), capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"pandoc stopped with code {result.returncode}")
    lines = mark_divs(result.stdout).splitlines()
    return "\n".join(insert_note(lines, source_note(source, bibliography))) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("source", type=Path, help="the page's source, with pandoc citations")
    parser.add_argument("target", type=Path, help="the page to write, under docs/")
    parser.add_argument("--bibliography", type=Path, required=True, help="the references, a BibLaTeX .bib file")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    if shutil.which("pandoc") is None:
        parser.error("pandoc isn't installed (on a Mac: brew install pandoc)")
    for path in (args.source, args.bibliography):
        if not path.is_file():
            parser.error(f"no file {path}")
    try:
        page = cite_page(args.source, args.bibliography)
    except RuntimeError as error:
        log.error("%s: %s", args.source.name, error)
        return 1
    args.target.parent.mkdir(parents=True, exist_ok=True)
    args.target.write_text(page, encoding="utf-8")
    log.info("wrote %s (%d lines)", args.target, page.count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
