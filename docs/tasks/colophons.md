# Find the colophons

!!! info "On this page"
    The task's description, as its `README.md` gives it in the task's folder.
    **The data:** the folder `colophons` on [SURFdrive](https://surfdrive.surf.nl/s/YFdPW5raGABtNyg); the files this
    description names (`metadata.jsonl`, `sample_submission.json`, `checksums.tsv`) come with it.
    **The toolkit** loads the data, draws the pages, runs the baselines and scores:
    [its README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit#task-colophons).
    **Submissions** go to the [leaderboard](../leaderboard.md), until Friday 11 December 2026, 23:59 CET.

## Context

The evidence about the date, place and circumstances in which handwritten books were produced is invaluable for exploring the transmission of texts in the Middle Ages. Often, though not always, such information is contained in so-called _colophons_, the notes left by scribes at the end of a text or of a whole book. The extent of detail, the wording and the information contained in colophons vary. In general, however, they record a combination of the following: who was responsible for the book, when, where and for whom it was written, or how long the work took.

Colophons are arguably the most direct and reliable evidence for dating and localizing medieval manuscripts and for the history of their production. Since they often allow a more precise contextualization than codicological or palaeographical analysis alone, being able to identify them is important for cataloguing. The task is challenging, though: colophons have no stable formulation or look, and their models diverge chronologically and geographically. Often a few lines of text, colophons can be visually very prominent or, in contrast, vanish in the body of the text. They can be carefully written, but also heavily abbreviated. They can easily be confused visually with a rubric, an explicit or an incipit.

As more and more manuscripts become available digitally and can be transcribed, the question is how colophons can be found in the reproductions at scale, to assist cataloguing or investigations into book history.

The task models the identification of colophons as part of cataloguing work, or of work focused on the colophons themselves: their forms or language. Since the quality of automatic transcription varies with the hand and with the quality of the digitization, the textual signal alone may not suffice to identify colophons, which is why it is useful to employ spatial and visual cues as well.

## Task

Find colophons.

Each reproduction of a medieval manuscript page contains at least one colophon. For every page, provide a box (`[x, y, width, height]`, in the page's pixels) for each colophon you identified on that page.

## Scoring criteria

A colophon is considered found when one of your boxes overlaps one of its boxes by at least half (IoU ≥ 0.5). A colophon that runs over columns has a box for each part, and a box on any one of its parts finds it. Each of your boxes finds one colophon at most, and each colophon is found once: give one box per colophon, since a second box on the same colophon counts as a false positive. Your identification method is evaluated using F1 over all colophons.

## Colophon region

A bounding box enclosing the colophon's text on the page, whose normalized transcription appears under `text`. Depending on the orientation of the page, the region may include fragments of the surrounding text, especially where the colophon shares part of a line with it. A colophon that runs over two columns may have several boxes. Train and dev provide a representative selection of examples.

## Data

| Split | Pages | Colophons | Manuscripts |
|---|---|---|---|
| `train` | 1224 | 1230 | 489 |
| `dev` | 180 | 180 | 69 |
| `test` | 367 | 375 | 161 |

The splits are by manuscript, and the same manuscript cannot appear in two splits. Test and dev hold manuscripts with at most 20 colophons each. Shelfmarks, catalogue information, and the embedded image metadata are excluded.

Since the data was prepared from existing catalogue records, participants are kindly asked not to shortcut the task by identifying the manuscripts, or by looking up their colophons in catalogues or databases.

Besides the page's image, each page comes with automatically identified written lines and their transcriptions. These were obtained using Kraken to identify written lines and transcribe them with the CATMuS Medieval graphemic recognition model. While all colophon boxes were manually checked, coordinates of written lines and their transcriptions were neither corrected nor reviewed.

Each split is a folder with `metadata.jsonl` (one page per line) and `images/` (the page images, JPEG, at most 2500 pixels high, upright). Coordinates are in the page image's pixels, as `[x, y]` points; a box is `[x, y, width, height]`.

<figure markdown="span">
  [![Two train pages with their data: a colophon's box and its coordinates; a colophon over two columns, with a box for each part](../assets/colophons-page.svg)](../assets/colophons-page.svg)
  <figcaption>Basel, Universitätsbibliothek, A I 32, f. 137v (e-codices, CC0 1.0); Praha, Národní knihovna České republiky, V G 1, f. 272r (Manuscriptorium, CC BY-NC 4.0). Lines, boxes and coordinates as the train split gives them.</figcaption>
</figure>

A page:

- `id`: the page's number in the task, which submissions use; `file_name`: its image, `images/<id>.jpg`; `width`, `height`; `manuscript`: its manuscript's number (`m0001`, …), the same for every page of a manuscript, to group pages (e.g., to validate across manuscripts) without naming them.
- `lines`: the page's lines in a geometric reading order, as Kraken detected and transcribed them using the CATMuS Medieval model; they are not corrected. Each line has `text`, `baseline` and `polygon` (points), `confidence`.
- `colophons` (train and dev only): the colophons on the page, top to bottom, all checked by hand. Each colophon has:
    - `boxes`: where it is, drawn by hand: one box, or one for each part when it runs over columns;
    - `lines`: the 0-based positions, in the page's `lines`, of the lines whose baseline's midpoint lies inside one of its boxes, and `lines_text`, their text, joined by line breaks. They are found automatically: they give the colophon as the page's transcription has it, graphemic and uncorrected, in whole lines, so they can hold text on either side of the colophon;
    - `languages`: its languages' codes (`lat`, `ces`, `deu`, …);
    - `text`: its edited text, with abbreviations expanded, spelling regularized and punctuation added, so it does not match the page's lines character for character;
    - `features`: its visual features, `script_change`, `script_colour_change`, `layout_change`, `blank_space`, `line_break`, `later_layer`, `highlight`, `graphical_element`, `erasure`: each `yes` or `no`, or for `later_layer` also `maybe`.

## Getting the data

The data is on SURFdrive, in the workshop's folder, which opens without an account from the link the organisers sent. In a browser: open the link, then the folder `colophons`, and download `colophons.zip`. Unzipped, it gives the folder `colophons`, with the splits `train`, `dev` and `test`.

On the command line, or in a notebook with `!` before each line (e.g., in Colab), with the folder's link in place of `LINK`:

```
wget -O colophons.zip "LINK/download?path=%2Fcolophons&files=colophons.zip"
unzip -q colophons.zip
```

Without `wget` (e.g., on macOS): `curl -L -o colophons.zip "LINK/download?path=%2Fcolophons&files=colophons.zip"`.

## Loading the data

With plain Python:

```python
import json
pages = [json.loads(line) for line in open("colophons/train/metadata.jsonl", encoding="utf-8")]
```

With Hugging Face's `datasets` (images as PIL images), each split on its own, since test has no `colophons`:

```python
from datasets import load_dataset
data = {
    split: load_dataset("imagefolder", data_dir=f"colophons/{split}", split="train")
    for split in ("train", "dev", "test")
}
```

## Baselines

Two simple baselines illustrate the task and give a floor to beat. Neither requires training: both rely only on the automatically identified lines and their transcriptions.

- **Last lines.** Since colophons tend to close a text, the baseline proposes one box around the page's last three lines in reading order.
- **Keywords.** Colophons often contain formulaic words, which the baseline looks for in the lines' transcriptions, once the abbreviation marks are resolved into plain letters (e.g., `ſ` as _s_, `ꝑ` as _p_, `⁊` as _et_): _explicit_, _expliciunt_, _finit_, _finis_, _finitus_, _anno domini_, _amen_, _deo gracias_, _scripsit_, _scriptus_ and _per manus_. It proposes a box around each run of consecutive lines containing one of these words and, on a page where no line does, the last three lines.

Both are implemented in the [workshop's toolkit](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit), whose notebook `notebooks/colophons.ipynb` runs and scores them on dev. Their scores on test are on the leaderboard, under the team "baselines".

## Submissions

One JSON file for the test pages, by their `id`: `{id: [{"box": [x, y, w, h]}, ...]}`, a box for each colophon, in each page image's pixels. `sample_submission.json` gives every test page its bottom quarter: valid, and a floor to beat. The workshop's toolkit scores submissions and sends them to the leaderboard.

## Sources

The images come from these libraries' digital collections, under their terms:

- Germanisches Nationalmuseum, Bibliothek: Public Domain Mark 1.0
- Manuscriptorium: CC BY-NC 4.0
- National Library of Sweden (Kungliga biblioteket): Public Domain Mark 1.0
- Parker Library, Corpus Christi College, Cambridge (Stanford University Libraries): CC BY-NC 4.0
- Staatsbibliothek zu Berlin – Preußischer Kulturbesitz: Public Domain Mark 1.0
- Stadtbibliothek im Bildungscampus Nürnberg: Public Domain Mark 1.0
- Sächsische Landesbibliothek – Staats- und Universitätsbibliothek Dresden (SLUB): Public Domain Mark 1.0
- Universitätsbibliothek Basel (e-codices, e-manuscripta.ch): CC0 1.0 or Public Domain Mark 1.0, by manuscript
- Universitätsbibliothek Erfurt (Digitale Historische Bibliothek Erfurt/Gotha): CC BY-NC-SA 4.0
- Universitätsbibliothek Leipzig: undefined
- img.scribes.ff.cuni.cz: used with permission of Jakub Kozák

The dataset was collected and prepared by Jakub Kozák within the project "Innovation and Inertia: The End of Medieval Scribes" (1 October 2024 – 30 September 2026), funded by ERC-CZ (Czech Ministry of Education, Youth and Sports, grant LL2408; PI Prof. Dr. Lucie Doležalová).

The data is shared for the workshop only, by courtesy of Jakub Kozák. We kindly ask you not to pass it on.

`checksums.tsv` gives every file's size and SHA-256.
