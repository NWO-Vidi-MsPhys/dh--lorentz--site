# Find where texts begin, and identify them

!!! warning "Still being finalised"
    The pages are being checked by hand until 3 December; the data comes to SURFdrive by 4 December, and the
    description below may still change until then.

!!! info "On this page"
    The task's description, as its `README.md` gives it in the task's folder.
    **The data:** the folder `beginnings` on [SURFdrive](https://surfdrive.surf.nl/s/YFdPW5raGABtNyg); the files this
    description names (`metadata.jsonl`, `inventory.jsonl`, `sample_submission.json`, `checksums.tsv`) come with it.
    **The toolkit** loads the data, draws the pages, runs the baselines and scores:
    [its README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit#task-beginnings).
    **Submissions** go to the [leaderboard](../leaderboard.md), until Friday 11 December 2026, 23:59 CET.

Version 2026-12-02.

## Context

Recent advances in automatic text recognition make it possible to retrieve immense textual corpora from the increasingly available digital reproductions of medieval manuscripts. Yet the potential of these methods for cataloguing remains underexplored.

The task models a situation we consider typical of cataloguing work: one needs not merely to transcribe a digital reproduction but to extract structured information from it, such as the contents of the manuscript. Moreover, a bare list of the works a codex witnesses is often insufficient. Newly extracted information remains difficult to manage unless it is linked to existing external knowledge or labelled as potentially new. It should also be traceable back to the digital surrogate, so that cataloguers can control the quality of the automated steps. The task described below addresses these issues.

## Task

Each image is a page of a medieval Latin manuscript, from the 7th to the 13th century. On most pages one text or more begins: a sermon, a homily, a gospel reading, a saint's life, etc.

For each beginning you find:

1. point at where it starts: a point on its heading (a rubric, or a section title directly above it), if it has one, or on the first line of its text;
2. link it: if its text is in the inventory provided with the task, name its record; you may name up to three records, the best first. If the text is not in the inventory, name none.

Some pages hold no beginning, though something on them may look like one.

## Scoring criteria

A beginning is found when your point lies inside its boxes (its heading and the opening of its text) or on one of its lines. The train and dev splits show many examples of where the points should fall. Identifying the beginnings is scored by F1.

A link is right when the first record you name is a record of the text whose beginning your point found. Links are scored by F1: precision over the links you give, recall over the beginnings whose text is in the inventory; recall at three records is reported beside it.

## What is a beginning?

A beginning is the place where a textual unit starts: a sermon, a homily, a gospel reading written out before a homily, a prologue, a letter, a life, a prayer, etc. The notion is broader than the more common "incipit", the opening words of a text or of its part: a beginning also includes the heading, rubric, number, etc. directly preceding them.

A gospel reading, with the (section) title before it, is a beginning of its own; the homily on it begins with its rubric. A text whose rubric ends one page begins on the page where its words begin, since a beginning found on the page before would be of little help.

Structural units within texts, such as parts, chapters and sections, could also be considered beginnings, but they are out of the scope of this task. Headings of series of texts, lists of chapters, running titles and marginal notes are not beginnings either.

## Data

| Split | Pages | Beginnings | In the inventory | Gospel readings | Pages where nothing begins | Manuscripts |
|---|---|---|---|---|---|---|
| `train` | 624 | 790 | 550 | 195 | 53 | 11 |
| `dev` | 124 | 141 | 119 | 21 | 5 | 2 |
| `test` | 189 | 235 | 159 | 76 | 12 | 3 |

No manuscript appears in two splits. The data gives no shelfmarks or other catalogue information identifying the manuscripts, and the metadata embedded in the images has been removed.

Since the data was prepared from the information in the [PASSIM database](https://passim.rich.ru.nl), participants are kindly asked not to shortcut the task by using it to identify the manuscripts.

Each split is a folder with `metadata.jsonl` (one page per line) and `images/` (the page images, JPEG, upright). Coordinates are in the page image's pixels, as `[x, y]` points; a box is `[x, y, width, height]`.

<figure markdown="span">
  [![A train page with its data: a gospel reading with its section title, and the homily on it with its rubric, each a box over its first lines, with a submission's point in each](../assets/beginnings-page.svg)](../assets/beginnings-page.svg)
  <figcaption>Basel, Universitätsbibliothek, B IV 26, f. 112v (e-codices, CC0 1.0). Lines and boxes as the train split gives them; the points show where a submission's could fall.</figcaption>
</figure>

A page:

- `id`: the page's number in the task, which submissions use; `file_name`: its image, `images/<id>.jpg`; `width`, `height`; `manuscript`: its manuscript's number (`m0001`, …), the same for every page of a manuscript.
- `lines`: the page's lines, in a geometric reading order, found and transcribed automatically with Kraken and a graphemic CATMuS model; neither their positions nor their transcription has been corrected. Each has its `text`, `baseline` and `polygon` (points), and `confidence`.
- `beginnings` (train and dev only): the beginnings on the page, top to bottom, all checked by hand; empty on pages where nothing begins. Each beginning has:
    - `boxes`: where it is, drawn by hand: one box, or one in each column when it runs over two;
    - `lines`: the 0-based positions, in the page's `lines`, of the lines at least 65% of whose polygon lies inside its boxes. They are found automatically: they show what the boxes hold, not where the beginning ends. The beginning need not fill them all, nor do they fit the boxes exactly;
    - `lines_text`: those lines' text, joined by line breaks: the beginning as the page's automatic transcription has it, graphemic and uncorrected; whole lines, so it can hold text on either side of the beginning;
    - `records`: the ids of its text's records in the inventory: usually one, several when the inventory holds texts that open alike and cannot be told apart by their beginning; empty when its text is not in the inventory (a gospel reading, or a text the catalogue does not identify);
    - `catalogue_record`: how the PASSIM catalogue describes this text in this manuscript: its `section_title`, `rubric` and `incipit`, the manuscript's own words, normalized (lower case, `u` for `v`), and its `attributed_author`, the author the manuscript attributes it to, under the catalogue's standard name (the manuscript's spelling, if any, is in the rubric); each empty where the catalogue gives none; `null` for a beginning the catalogue does not list. The inventory's records, by contrast, describe the text in general: their `author` is who wrote it as far as is known, often not the author the manuscript names; their `incipit` may differ from this manuscript's; and they hold no rubric or section title.

A beginning's box, as a rule, contains its heading and runs down at least to the first line of its text; train and dev give many examples. On test, any point inside a beginning's boxes or on one of its lines finds it. Answers are points, not regions, because the lower limit of an incipit can rarely be defined graphically.

## Inventory of texts

`inventory.jsonl` holds 5016 records of the PASSIM catalogue's authority files, the texts you link against: the catalogue's approved files with an incipit, kept so that, as far as possible, no two of them open alike. Each record: `id` (what submissions name), `author`, `incipit`, `explicit`, the file's codes in Gryson's repertory (`gryson`), the Clavis Patrum Latinorum (`cpl`) and others (`other`), and `editions`: the editions PASSIM gives for the text, each its reference (`edition`) and `pages`; empty when it gives none. Most texts in test are not in train: linking them means finding them in the inventory.

## Getting the data

The data is on SURFdrive, in the workshop's folder, which opens without an account from the link the organisers sent. In a browser: open the link, then the folder `beginnings`, and download `beginnings.zip`. Unzipped, it gives the folder `beginnings`, with the splits `train`, `dev` and `test`, and the inventory.

On the command line, or in a notebook with `!` before each line (e.g., in Colab), with the folder's link in place of `LINK`:

```
wget -O beginnings.zip "LINK/download?path=%2Fbeginnings&files=beginnings.zip"
unzip -q beginnings.zip
```

Without `wget` (e.g., on macOS): `curl -L -o beginnings.zip "LINK/download?path=%2Fbeginnings&files=beginnings.zip"`.

## Loading the data

With plain Python:

```python
import json
pages = [json.loads(line) for line in open("beginnings/train/metadata.jsonl", encoding="utf-8")]
records = [json.loads(line) for line in open("beginnings/inventory.jsonl", encoding="utf-8")]
```

With Hugging Face's `datasets` (images as PIL images), each split on its own, since test has no `beginnings`:

```python
from datasets import load_dataset
data = {
    split: load_dataset("imagefolder", data_dir=f"beginnings/{split}", split="train")
    for split in ("train", "dev", "test")
}
```

## Baselines

Two simple baselines illustrate the task and give a floor to beat. Neither requires training: both rely only on the automatically identified lines and their transcriptions.

- **Rubrics.** Beginnings are often announced by a rubric with formulaic words, which the baseline looks for in the lines' transcriptions, once the abbreviation marks are resolved into plain letters (e.g., `ſ` as _s_, `ꝑ` as _p_, `⁊` as _et_): _incipit_, _omelia_, _homilia_, _sermo_, _lectio_, _tractatus_, _epistola_, _prologus_, _vita_ and _passio_. It proposes a point at the start of each run of consecutive lines containing one of these words, without a link.
- **Incipits.** The baseline compares the opening of each line, read together with the next one, with the incipits of the inventory's records, by the character trigrams they share, once the abbreviation marks are resolved as above. Where a line opens as an incipit does, at a similarity chosen on dev, it proposes a point at the start of that line, or of the line above when that one contains one of the rubric words, linked to the three most similar records.

Both are implemented in the [workshop's toolkit](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit). Their scores on test are on the leaderboard, under the team "baselines".

## Submissions

One JSON file for the test pages, by their `id`: `{id: [{"point": [x, y], "records": [id, ...]}, ...]}`, a point for each beginning, in the page image's pixels, with up to three inventory ids, best first, or none (`[]`) for a text not in the inventory.

How it is scored:

- Beginnings: a point finds a beginning when it lies inside one of its boxes or on the polygon of one of its lines, or within 1% of the page's height of them. Each point is matched to at most one beginning and each beginning to at most one point, so that as many beginnings as possible are found; where a gospel reading's boxes and its homily's overlap, a point inside both finds whichever of them the matching scores best. F1 over all beginnings: a point that finds none (e.g., on a page where nothing begins) lowers precision; a beginning no point finds lowers recall.
- Links: the first id given with a point is its link, for the beginning that point finds. It is right when that beginning's text is in the inventory and the id is one of its `records`. F1: precision over the links given (a link whose point finds no beginning, or finds one whose text the inventory does not hold, or names the wrong record, lowers it), recall over the beginnings whose text is in the inventory. Recall with all three ids counted is reported beside it.

`sample_submission.json` gives every test page one point, at the start of its first line, linked to the record most frequent in train: valid, and a floor to beat. The workshop's toolkit scores submissions and sends them to the leaderboard.

## Sources

The texts' beginnings and the inventory come from the [PASSIM database](https://passim.rich.ru.nl), a research tool for patristic homiletics and its medieval transmission. Its data was collected within the project "Patristic Sermons in the Middle Ages" (PASSIM, 1 January 2019 – 30 June 2024), funded by the ERC (grant 802210), PI Dr. Shari Boodts.

The images come from these libraries' digital collections, under their terms:

- Bibliothèque nationale de France (Gallica): no copyright, non-commercial use
- Durham Priory Library Project, Durham University and Durham Cathedral: CC BY-NC-ND 4.0
- Herzog August Bibliothek Wolfenbüttel: CC BY-SA 3.0 DE
- München, Bayerische Staatsbibliothek: Public Domain Mark 1.0
- Universitätsbibliothek Würzburg (Franconica): no terms stated
- Ville de Toulouse, Établissement de conservation-Rosalis, Ms. 1161: reuse with this credit
- e-codices, Virtual Manuscript Library of Switzerland: CC BY-NC 4.0 or CC0 1.0, by manuscript

`checksums.tsv` gives every file's size and SHA-256.
