# Find the colophons

!!! info "On this page"
    The task's description, as its `README.md` gives it in the task's folder.
    **The data:** the folder `colophons` on [SURFdrive](https://surfdrive.surf.nl/s/YFdPW5raGABtNyg); the files this
    description names (`metadata.jsonl`, `sample_submission.json`, `checksums.tsv`) come with it.
    **The toolkit** loads the data, draws the pages, runs the baselines and scores:
    [its README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit#the-colophon-task).
    **Submissions** go to the [leaderboard](../leaderboard.md), until Friday 11 December 2026, 23:59 CET.

## Context

The evidence about the date, place and circumstances in which handwritten books were produced is invaluable for exploring the transmission of texts in the Middle Ages. Often, though not always, such information is contained in so-called _colophons_, the notes left by scribes at the end of a text or of a whole book. The extent of detail, the wording and the information contained in colophons vary. In general, however, they record a combination of the following: who was responsible for the book, when, where and for whom it was written, or how long the work took.

Colophons are arguably the most direct and reliable evidence for dating and localizing medieval manuscripts and for the history of their production. Since they often allow a more precise contextualization than codicological or palaeographical analysis alone, being able to identify them is important for cataloguing. The task is challenging, though: colophons have no stable formulation or look, and their models diverge chronologically and geographically. Often a few lines of text, colophons can be visually very prominent or, in contrast, vanish in the body of the text. They can be carefully written, but also heavily abbreviated. They can easily be confused visually with a rubric, an explicit or an incipit.

As more and more manuscripts become available digitally and can be transcribed, the question is how colophons can be found in the reproductions at scale, to assist cataloguing or investigations into book history.

The task models the identification of colophons as part of cataloguing work, or of work focused on the colophons themselves: their forms or language. Since the quality of automatic transcription varies with the hand and with the quality of the digitization, the textual signal alone may not suffice to identify colophons, which is why it is useful to employ spatial and visual cues as well.

## The task

Find colophons.

Each reproduction of a medieval manuscript page contains at least one colophon. For every page, provide a box (`[x, y, width, height]`, in the page's pixels) for each colophon you identified on that page.

## Scoring criteria

A colophon is considered found when one of your boxes overlaps one of its boxes by at least half (IoU ≥ 0.5). A colophon that runs over columns has a box for each part, and a box on any one of its parts finds it. Each of your boxes finds one colophon at most, and each colophon is found once: give one box per colophon, since a second box on the same colophon counts as a false positive. Your identification method is evaluated using F1 over all colophons.

## The data

| Split | Pages | Colophons | Manuscripts |
|---|---|---|---|
| `train` | 1224 | 1230 | 489 |
| `dev` | 180 | 180 | 69 |
| `test` | 367 | 375 | 161 |

The splits are by manuscript, and the same manuscript cannot appear in two splits. Test and dev hold manuscripts with at most 20 colophons each. Shelfmarks, catalogue information, and the embedded image metadata are excluded.

Besides the page's image, each page comes with automatically identified written lines and their transcriptions. These were obtained using Kraken to identify written lines and transcribe them with the CATMuS Medieval graphemic recognition model. While all colophon boxes were manually checked, coordinates of written lines and their transcriptions were neither corrected nor reviewed.

Each split is a folder with `metadata.jsonl` (one page per line) and `images/` (the page images, JPEG, at most 2500 pixels high, upright). Coordinates are in the page image's pixels, as `[x, y]` points; a box is `[x, y, width, height]`.

<figure markdown="span">
  [![Two train pages with their data: a colophon's box and its coordinates; a colophon over two columns, with a box for each part](../assets/colophons-page.svg)](../assets/colophons-page.svg)
  <figcaption>Basel, Universitätsbibliothek, A I 32, f. 137v (e-codices, CC0 1.0); Praha, Národní knihovna České republiky, V G 1, f. 272r (Manuscriptorium). Lines, boxes and coordinates as the train split gives them.</figcaption>
</figure>

A page:

- `id`: the page's number in the task, which submissions use; `file_name`: its image, `images/<id>.jpg`; `width`, `height`; `manuscript`: its manuscript's number (`m0001`, …), the same for every page of a manuscript, to group pages (e.g., to validate across manuscripts) without naming them.
- `lines`: the page's lines in a geometric reading order, as Kraken detected and transcribed them using the CATMuS Medieval model; they are not corrected. Each line has `text`, `baseline` and `polygon` (points), `confidence`.
- `colophons` (train and dev only): the colophons on the page, top to bottom, all checked by hand. Each colophon has:
    - `boxes`: where it is, drawn by hand: one box, or one for each part when it runs over columns;
    - `lines`: the 0-based positions, in the page's `lines`, of the lines whose baseline's midpoint lies inside one of its boxes, and `lines_text`, their text, joined by line breaks. They are found automatically: they give the colophon as the page's transcription has it, graphemic and uncorrected, in whole lines, so they can hold text on either side of the colophon;
    - `languages`: its languages' codes (`lat`, `ces`, `deu`, …);
    - `text`: its edited text, with abbreviations expanded, spelling regularized and punctuation added, so it doesn't match the page's lines character for character;
    - `features`: its visual features, `script_change`, `script_colour_change`, `layout_change`, `blank_space`, `line_break`, `later_layer`, `highlight`, `graphical_element`, `erasure`: each `yes` or `no`, or for `later_layer` also `maybe`.

## Loading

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

## Submissions

One JSON file for the test pages, by their `id`: `{id: [{"box": [x, y, w, h]}, ...]}`, a box for each colophon, in each page image's pixels. `sample_submission.json` gives every test page its bottom quarter: valid, and a floor to beat. The workshop's toolkit scores submissions and sends them to the leaderboard.

## The images

| Source | Pages |
|---|---|
| imagines.manuscriptorium.com | 1362 |
| img.scribes.ff.cuni.cz | 288 |
| iiif.ub.uni-leipzig.de | 28 |
| www.e-manuscripta.ch | 21 |
| stacks.stanford.edu | 21 |
| images.iiif.slub-dresden.de | 17 |
| www.e-codices.unifr.ch | 11 |
| iiif.manuscripta.se | 8 |
| content.staatsbibliothek-berlin.de | 6 |
| dhb.thulb.uni-jena.de | 4 |
| data.kb.se | 2 |
| online-service.nuernberg.de | 2 |
| dlib.gnm.de | 1 |

The images come from these libraries' digital collections under their own terms (Manuscriptorium's under CC BY-NC 4.0). They're shared for the workshop only: please use them there, and don't pass them on.

`checksums.tsv` gives every file's size and SHA-256.
