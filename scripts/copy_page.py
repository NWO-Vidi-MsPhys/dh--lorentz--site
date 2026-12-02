"""Copy a Markdown file written elsewhere (e.g., a task's README) into one of the site's pages.

The page gets the file's text, with a note after its title and, optionally, a drawing in its data section, before
the line that starts describing a page (or another line, with --figure-before). Lists are made valid for
Python-Markdown, which MkDocs uses: it needs a blank line before a list, and nested items indented by four spaces
where GitHub accepts two.

    python scripts/copy_page.py <task folder>/README.md docs/tasks/colophons.md \
        --note scripts/page_notes/colophons.md \
        --figure assets/colophons-page.svg --figure-alt "A page with its lines and a colophon's box"
"""

import argparse
import logging
import re
import sys
from pathlib import Path

log = logging.getLogger("copy_page")

LIST_ITEM = re.compile(r"^( *)([-*+]|\d+[.)]) ")
FENCE = re.compile(r"^ *(```|~~~)")
CODE_SPAN = re.compile(r"`[^`]*`")
FIGURE_ANCHOR = "A page:"
DATA_SECTIONS = ("## Data", "## The data")


def fix_lists(lines: list[str]) -> list[str]:
    """Lists as Python-Markdown reads them: a blank line before a list that follows a paragraph, nested items
    indented by four spaces rather than two, and a code block inside an item indented by four."""
    out: list[str] = []
    in_fence = False
    in_list = False
    fence_shift = 0
    for line in lines:
        fence = FENCE.match(line)
        if fence and not in_fence:
            in_fence = True
            indent = len(line) - len(line.lstrip(" "))
            fence_shift = 4 - indent if in_list and 0 < indent < 4 else 0
        elif fence:
            in_fence = False
            out.append(" " * fence_shift + line)
            continue
        if in_fence:
            out.append(" " * fence_shift + line if line.strip() else line)
            continue
        item = LIST_ITEM.match(line)
        if not line.strip():
            in_list = False
        elif item:
            indent = len(item.group(1))
            if indent == 0 and not in_list and out and out[-1].strip():
                out.append("")
            if in_list and indent % 4 == 2:
                line = " " * indent + line
            in_list = True
        elif not line.startswith(" "):
            in_list = False
        out.append(line)
    return out


def unescape_table_code(lines: list[str]) -> list[str]:
    """A pipe escaped inside a table's code span (`a \\| b`) as a plain pipe: Python-Markdown splits cells around
    code spans, and would show the backslash."""
    out: list[str] = []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
        if not in_fence and line.lstrip().startswith("|"):
            line = CODE_SPAN.sub(lambda m: m.group(0).replace("\\|", "|"), line)
        out.append(line)
    return out


def insert_note(lines: list[str], note: str) -> list[str]:
    """The note right after the first level-one heading, or on top if there is none."""
    block = ["", *note.strip("\n").splitlines()]
    for i, line in enumerate(lines):
        if line.startswith("# "):
            rest = lines[i + 1 :]
            return lines[: i + 1] + block + ([] if rest and not rest[0].strip() else [""]) + rest
    return block[1:] + [""] + lines


def insert_figure(lines: list[str], figure: str, anchor: str = FIGURE_ANCHOR) -> list[str]:
    """The figure before the first line that starts with anchor, or at the end of the data section ("## Data" or
    "## The data")."""
    block = [figure, ""]
    for i, line in enumerate(lines):
        if line.startswith(anchor):
            return lines[:i] + block + lines[i:]
    start = next((i for i, line in enumerate(lines) if line.strip() in DATA_SECTIONS), None)
    if start is None:
        raise ValueError(f'no line starting with "{anchor}" and no data section for the figure')
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    log.warning('no line starting with "%s": the figure goes at the end of "%s"', anchor, lines[start].strip())
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    rest = lines[end:]
    return lines[:end] + ["", figure] + ([] if rest and not rest[0].strip() else [""]) + rest


def figure_markdown(path: str, alt: str, caption: str | None = None) -> str:
    """A centred, captioned image that opens at full size, as Material renders it with md_in_html. The caption is
    the description unless given."""
    caption = caption or alt
    return f'<figure markdown="span">\n  [![{alt}]({path})]({path})\n  <figcaption>{caption}</figcaption>\n</figure>'


def copy_page(text: str, note: str | None = None, figure: str | None = None,
              figure_before: str = FIGURE_ANCHOR) -> str:
    """The page's Markdown from the copied file's text."""
    lines = unescape_table_code(fix_lists(text.splitlines()))
    if figure:
        lines = insert_figure(lines, figure, figure_before)
    if note:
        lines = insert_note(lines, note)
    return "\n".join(lines).rstrip("\n") + "\n"


def relative_to_page(asset: str, target: Path, docs: Path) -> str:
    """An asset's path under docs/, as the page at target links it."""
    depth = len(target.resolve().relative_to(docs.resolve()).parts) - 1
    return "../" * depth + asset


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("source", type=Path, help="the Markdown file to copy, e.g. a task's README.md")
    parser.add_argument("target", type=Path, help="the page to write, under docs/")
    parser.add_argument("--note", type=Path, help="a Markdown file to put after the title")
    parser.add_argument("--figure", help="an image under docs/, e.g. assets/colophons-page.svg")
    parser.add_argument("--figure-alt", default="", help="the image's description, for those who can't see it")
    parser.add_argument("--figure-caption", help="the caption under the image (default: its description)")
    parser.add_argument("--figure-before", default=FIGURE_ANCHOR,
                        help=f'the image goes before the first line starting with this (default: "{FIGURE_ANCHOR}")')
    parser.add_argument("--docs", type=Path, default=Path("docs"), help="the pages' folder (default: docs)")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    if args.figure and not (args.docs / args.figure).is_file():
        parser.error(f"no image {args.docs / args.figure}")
    note = args.note.read_text(encoding="utf-8") if args.note else None
    figure = None
    if args.figure:
        path = relative_to_page(args.figure, args.target, args.docs)
        figure = figure_markdown(path, args.figure_alt, args.figure_caption)
    try:
        page = copy_page(args.source.read_text(encoding="utf-8"), note, figure, args.figure_before)
    except ValueError as error:
        log.error("%s: %s", args.source.name, error)
        return 1
    args.target.parent.mkdir(parents=True, exist_ok=True)
    args.target.write_text(page, encoding="utf-8")
    log.info("wrote %s (%d lines)", args.target, page.count("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
