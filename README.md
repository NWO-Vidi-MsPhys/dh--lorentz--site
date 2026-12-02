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
| Home | `docs/index.md` | by hand |
| Programme | `docs/programme.md` | by hand |
| Tasks | `docs/tasks/colophons.md`, `docs/tasks/beginnings.md` | copied from each task's `README.md` |
| | `docs/tasks/decorations.md` | by hand, until the task's README exists |
| Leaderboard | `docs/leaderboard.md` | by hand: the scoring service in a frame |
| Practical information | `docs/practical.md` | by hand |
| Your team's GPU pod | `docs/gpu-pod.md` | copied from the toolkit's guide for participants |

The navigation is in `mkdocs.yml`; the drawings of the tasks' data in `docs/assets/`.

## Updating a copied page

A task's README changes with its data. `scripts/copy_page.py` copies it into its page again: the README's text, the
box from `scripts/page_notes/` after its title, and the drawing of its data before the description of a page; it
also makes the README's lists valid for MkDocs. With each task's folder at hand:

```
.venv/bin/python scripts/copy_page.py <colophons folder>/README.md docs/tasks/colophons.md --note scripts/page_notes/colophons.md --figure assets/colophons-page.svg --figure-alt "A page with its written lines, and a colophon's boxes: one box, or a box for each part over two columns"
.venv/bin/python scripts/copy_page.py <beginnings folder>/README.md docs/tasks/beginnings.md --note scripts/page_notes/beginnings.md --figure assets/beginnings-page.svg --figure-alt "A page with two beginnings, a gospel reading and the homily on it: each a box holding its heading and its first lines, and a point inside it"
.venv/bin/python scripts/copy_page.py <pod guide>.md docs/gpu-pod.md --note scripts/page_notes/gpu-pod.md
```

Then look at the result (`mkdocs serve`) and commit it.

## Tests

```
.venv/bin/python -m unittest discover -s tests
```

## Publishing

`.github/workflows/publish.yml` runs the tests, builds the site with `--strict` and publishes it on GitHub Pages on
every push to `main`; on a pull request, it only builds. In the repository's settings, Pages takes its source from
"GitHub Actions".

## Licence

The site's texts © 2026 Gleb Schmidt, under the Creative Commons Attribution 4.0 International licence (CC BY 4.0):
see [LICENSE](LICENSE).
