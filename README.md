# dh--lorentz--site

The website of the workshop "Universal Access to Medieval Manuscripts" (7–11 December 2026, Lorentz Center, Leiden):
practical information, the shared tasks, datasets, and leaderboard. Published at
https://nwo-vidi-msphys.github.io/dh--lorentz--site/.

The site is static: pages written in Markdown in `docs/`, built by [MkDocs](https://www.mkdocs.org) with the
[Material](https://squidfunk.github.io/mkdocs-material/) theme into a folder of HTML (`site/`, which git ignores)
that any web server can serve.

## Preview and build

With Python 3.10 or newer:

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/mkdocs serve
```

`mkdocs serve` shows the site at http://127.0.0.1:8000 and rebuilds it as pages change. `mkdocs build --strict`
writes `site/`, and fails on a broken link or a missing page.

## The pages

| Page | File | Written |
|---|---|---|
| Workshop | `docs/index.md` | by hand |
| Programme | `docs/programme.md` | by hand |
| Hackathon | `docs/tasks/colophons.md`, `docs/tasks/beginnings.md`, `docs/tasks/decorations.md` | copied from each task's `README.md` |
| Hackathon: models and tools | `docs/models.md` | written by pandoc from `references/models.md` and the references in `docs/assets/models.bib` |
| Hackathon: leaderboard | `docs/leaderboard.md` | by hand: the scoring service in a frame |
| Practical information | `docs/practical.md` | by hand |
| Your team's GPU pod | `docs/gpu-pod.md` | copied from the toolkit's guide for participants |

The navigation is in `mkdocs.yml`; the tasks' pages drawn with their data in `docs/assets/`.

## Updating a copied page

A task's README changes with its data. `scripts/copy_page.py` copies it into its page again: the README's text, with
pages drawn with their data before the description of a page (or of an item, with `--figure-before`); it also makes
the README's lists valid for MkDocs. With each task's folder at hand:

```
.venv/bin/python scripts/copy_page.py <colophons folder>/README.md docs/tasks/colophons.md --figure assets/colophons-page.svg --figure-alt "Two train pages with their data: a colophon's box and its coordinates; a colophon over two columns, with a box for each part" --figure-caption "Basel, Universitätsbibliothek, A I 32, f. 137v (e-codices, CC0 1.0); Praha, Národní knihovna České republiky, V G 1, f. 272r (Manuscriptorium, CC BY-NC 4.0). Lines, boxes and coordinates as the train split gives them."
.venv/bin/python scripts/copy_page.py <beginnings folder>/README.md docs/tasks/beginnings.md --figure assets/beginnings-page.svg --figure-alt "A train page with its data: a gospel reading with its section title, and the homily on it with its rubric, each a box over its first lines, with a submission's point in each" --figure-caption "Basel, Universitätsbibliothek, B IV 26, f. 112v (e-codices, CC0 1.0). Lines and boxes as the train split gives them; the points show where a submission's could fall."
.venv/bin/python scripts/copy_page.py <decorations folder>/README.md docs/tasks/decorations.md --figure assets/decorations-page.svg --figure-before "An item:" --figure-alt "Two dev pages with their items: a historiated initial's description, with the page it is on and its box; a page with five small miniatures, two of them items, each with its own box" --figure-caption "Brussel, Koninklijke Bibliotheek van België, 21974, f. 58v (CC0 1.0); Den Haag, Huis van het boek, MMW 10 F 14, f. 91r (eCodicesNL, CC BY 4.0). Descriptions, pages and boxes as the dev split gives them."
.venv/bin/python scripts/copy_page.py <pod guide>.md docs/gpu-pod.md
```

Then look at the result (`mkdocs serve`) and commit it.

## Updating the page of models and tools

The page's text is in `references/models.md`, with citations as pandoc writes them (`[@key]`, `[@key1; @key2]`, or
`@key` for "Author (year)"); the references are in `docs/assets/models.bib`, in BibLaTeX, which the page offers for
download. `scripts/cite_page.py` has [pandoc](https://pandoc.org) (on a Mac: `brew install pandoc`) write the page,
with the author and year in the text, linked to the references at its end:

```
.venv/bin/python scripts/cite_page.py references/models.md docs/models.md --bibliography docs/assets/models.bib
```

It stops on a key that the `.bib` lacks. Then look at the result and commit all three files.

## Tests

```
.venv/bin/python -m unittest discover -s tests
```

The tests that run pandoc are skipped where it isn't installed.

## Publishing

`.github/workflows/publish.yml` runs the tests, builds the site with `--strict` and publishes it on GitHub Pages on
every push to `main`; on a pull request, it only builds. In the repository's settings, Pages takes its source from
"GitHub Actions".

## Licence

The site's texts © 2026 Gleb Schmidt, under the Creative Commons Attribution 4.0 International licence (CC BY 4.0):
see [LICENSE](LICENSE).
