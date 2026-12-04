# Find the described decorations

Version 2026-12-04.

## Context

This challenge revolves around the illustrations in medieval manuscripts. These illustrations may vary in size between a full-page miniature and a small narrative element in the margin or integrated in an initial. Here, we aim to connect currently disconnected data repositories. The Byvanck database provides narrative descriptions of all miniatures in Dutch manuscripts but has relatively few images of the illustrations. These images are available through the libraries and museums that currently house the manuscripts in which the illustrations are found. Many manuscripts have already been fully digitised although some holding institutions have published only a selected number of (illustrated) pages.

An automated process that connects the illustrations embedded in the digital facsimiles with the scholarly descriptions in the database would make the manuscripts more accessible to both cataloguers and scholars by bringing together scattered pieces of textual and visual information.

The task models the identification of a described decoration in a Byvanck record with the matching page in the digital facsimile and, more specifically, the region of the folio that contains the illustration.

## Task

Given one or more descriptions of decorations and a digital reproduction of a late medieval manuscript, find the page and the region of each described decoration.

You will get 112 data points, the items of dev and test (16 in dev, with their answers, and 96 in test), each being a description of one decoration: a full-page miniature, a smaller miniature, a historiated initial, a drawing, etc. With each data point, you receive all pages of the manuscript's digital reproduction, as images. Data points may share a manuscript, and a single page can contain more than one of them.

For each data point, provide:

- the page of the manuscript that contains the described decoration;
- a bounding box on the identified page that surrounds the described decoration (`[x, y, width, height]`, in the page image's pixels).

The task focuses on two scenes. The decorations were selected by RKD and Illuminare scribendo (Research and projects in Art History), and nearly all show the Annunciation (Iconclass `73A5`) or the Crucifixion (`73D6`): in dev, 6 Annunciations and 10 Crucifixions of 16 items; in test, 39 Annunciations and 54 Crucifixions of 96 items, and 3 items in all show another subject. Train covers every subject: among its 10,067 images, 174 show the Annunciation and 204 the Crucifixion; their codes select them. The other scenes in a manuscript are what the right page has to be told apart from.

## Scoring criteria

- **Page accuracy:** the share of the items whose answer names the right page. An item without an answer counts as wrong.
- **Region accuracy:** the share of the items whose answer names the right page, with a box that overlaps the decoration's box by at least half (IoU ≥ 0.5); an answer without a box can still be right on the page.

## Decoration region

The painted image with its frame; for a historiated initial, the initial. Borders and text outside it are left out. Where several decorations share a page, each has its own box. Dev's answers show many examples.

## Data

| Split | Items | Manuscripts | Pages |
|---|---|---|---|
| `train` | 10,067 images | 443 | 2,168 photos of whole pages |
| `dev` | 16 | 7 | 1,565 |
| `test` | 96 | 58 | 17,611 |

The splits are by manuscript, with no manuscript appearing in two splits. Unlike train and dev, test gives no shelfmark or other information about the manuscripts. Image metadata has been removed.

Since the data was prepared from RKD's records, participants are kindly asked not to hack the task by identifying test's manuscripts or by looking up their decorations in RKD's database directly.

### Dev and test

Each is a folder with `items.jsonl` (one item per line), `metadata.jsonl` (one page per line) and `images/` (the pages, JPEG, about 1,000 pixels on the long side).

An item:

- `id`: the item's number in the task, which submissions use (`0001`, …);
- `manuscript`: its manuscript's number (`m0001`, …), the same for every item and page of a manuscript: the pages to search are those with this number;
- `description`: the decoration as RKD's record describes it:
    - `title`: in Dutch (`nl`) and English (`en`); about one in five has the English only, its Dutch title empty;
    - `iconclass`: its subjects, each a `code` and its English `label` from iconclass.org (no label where iconclass.org does not know the code);
    - `kind`: in Dutch and English, e.g., "full-page miniature", "historiated initial", with its `iri`, the kind's term in RKD's thesaurus;
    - `date`, as RKD gives it, e.g., "ca. 1475-1500", with `begin` and `end`, the first and last year it allows;
    - `dimensions`: the decoration's `height` and `width`, with their `unit` ("mm", millimetres), where RKD gives them;
    - `text`: the text it illustrates, e.g., "Hours of the Virgin";
    - `artist`: a list of the painters, each with the `name` RKD gives, often "Anoniem" (anonymous), and the `iri` of RKD's record of the artist;
- `context`: the manuscript as RKD describes it: its `title`, in Dutch (e.g., "Getijdenboek", a book of hours); its `codicology` (material, leaves, size, layout, script, language) and `decoration` (a summary of the manuscript's decoration), with every reference to a leaf replaced by `[…]`;
- `rkd_photos`: RKD's own photos, `rkd_photos/<file>.jpg`, for 35 items (67 photos); empty for the others. Some show the decoration, some its page or the opening, and a few are small. They are an optional extra: the task is to find the decoration from its description. A run that uses them should say so in its description on the leaderboard;
- in dev only, the answer: `page` (the page's `id`) and `box`; and `source`: where the decoration is, as RKD and the library give it: the manuscript's `place` and `collection`, each with its IRI at RKD (`place_iri`, `collection_iri`), its `shelfmark` and IIIF `manifest`, and the page's `canvas`, its `image`, RKD's `folio` and RKD's `record`, the IRI of RKD's record of the decoration.

<figure markdown="span">
  [![](../assets/decorations-page.svg)](../assets/decorations-page.svg)
  <figcaption></figcaption>
</figure>

A page:

- `id`: the manuscript's number and the page's place in it, from 1 (`m0001-0001`, …), which submissions use;
- `file_name`: its image, `images/<manuscript>/<place>.jpg`; `width`, `height`; `manuscript`.

A manuscript's pages are those of the library's reproduction, in its order: covers, flyleaves and blank pages included. A few reproductions are not whole books: some hold a selection of photos of the decorated pages, sometimes several views of one page, and a few manuscripts survive as separate leaves, ordered by their numbers in the collection.

### Train

Unlike dev and test, train was not curated by hand. Dev and test were selected by RKD and Illuminare scribendo from the Byvanck database for the workshop. For each of their data points, the page was found in the IIIF manifest, and a bounding box was proposed automatically, from HORAE_Minit's detections of miniatures and initials where one fitted, then checked and corrected by hand. Train was compiled automatically from two sources:

- the KB and Huis van het Boek dataset "Medieval Illuminated Manuscripts": 5,030 illuminations with KB's descriptions, each cropped to the illumination. For 2,168 of them, a photo of the whole page is included as well;
- the rest of the Byvanck database: 5,037 photos of 3,863 decorations with RKD's descriptions. These are RKD's own photos, released under CC0. They show the decoration, its page or the whole opening, and many are in black and white. A decoration with several photos has one line per photo. Photos smaller than 400 pixels on the long side were left out.

From both sources, the selection keeps decorations with an Iconclass code, of the kinds found in dev and test, dated from about 1350 to 1550, from manuscripts that are not in dev or test.

Train therefore has no whole manuscripts and no bounding boxes: each image shows a decoration, not a page to search. You can use it to learn how descriptions match images of decorations.

Many decorations are described in both sources. Each of them appears in train only once, from KB. Two descriptions were taken to refer to the same decoration if they give the same shelfmark and folio (and, where a page has several decorations, the same Iconclass codes) or the same Iconclass codes, the same text and the same size (within 2 mm), and if their images share at least 30 matching points. A matching point is a small detail, e.g., the edge of a halo or a fold, found in both images at the same position relative to the other details. Two photos of the same decoration share hundreds of matching points; two different decorations, even of the same scene, share only a few. This way, 4,634 RKD records were matched to KB illuminations. For these, train keeps KB's line, adds RKD's Dutch title and years to it, and leaves out RKD's photos. Where the images did not confirm a match, both lines were kept. A manuscript in both sources is named once: RKD's lines of a manuscript that KB describes take KB's shelfmark.

`metadata.jsonl` has one line per image, and the images are in `images/`. Each line has:

- `id`: KB's id, or `RKD:<record>-<n>` for RKD's n-th photo of a record;
- `file_name`: the image; `page_file_name`: the photo of the whole page, if KB has one, otherwise `null`;
- `description`: the same fields as in dev and test, as far as the source provides them. KB's `title` is in English, with RKD's Dutch title added where RKD describes the same decoration, and so are `begin` and `end`; the IRIs come from RKD only;
- `manuscript`: KB's shelfmark, or the link to RKD's record of the manuscript; `folio`: as the source gives it; `origin`: from KB only;
- `link`: the image at KB's resolver, or RKD's record;
- `source`: `KB` or `RKD`.

## Getting the data

The data is on SURFdrive, in the workshop's folder, which opens without an account from the link the organisers sent. In a browser: open the link, then the folder `decorations`, and download `decorations.zip`. Unzipped, it gives the folder `decorations`, with the splits `train`, `dev` and `test`.

On the command line, or in a notebook with `!` before each line (e.g., in Colab), with the folder's link in place of `LINK`:

```
wget -O decorations.zip "LINK/download?path=%2Fdecorations&files=decorations.zip"
unzip -q decorations.zip
```

Without `wget` (e.g., on macOS): `curl -L -o decorations.zip "LINK/download?path=%2Fdecorations&files=decorations.zip"`.

## Loading the data

With plain Python, the pages to search for an item:

```python
import json

def read(path):
    return [json.loads(line) for line in open(path, encoding="utf-8")]

items = read("decorations/test/items.jsonl")
pages = read("decorations/test/metadata.jsonl")
by_manuscript = {}
for page in pages:
    by_manuscript.setdefault(page["manuscript"], []).append(page)
candidates = by_manuscript[items[0]["manuscript"]]
```

With Hugging Face's `datasets` (images as PIL images), each split's pages on their own:

```python
from datasets import load_dataset
pages = {
    split: load_dataset("imagefolder", data_dir=f"decorations/{split}", split="train")
    for split in ("train", "dev", "test")
}
```

## Baselines

Two simple baselines illustrate the task and give a floor to beat. Neither is trained or tuned: both use two published models as they are, SigLIP 2, which compares images with texts, and HORAE_Minit, which finds the decorations on a page.

- **Description.** SigLIP 2 compares the item's English title and the English labels of its Iconclass codes with every page of its manuscript, and takes the most similar page. On that page, HORAE_Minit finds the decorations, and SigLIP 2 picks the one most similar to the item; where it finds none, the box covers the page's middle, a tenth in from each side.
- **RKD's photos.** The same, but an item with RKD's photos is compared through them: the page and the decoration most similar to any of its photos. Items without photos are compared through their description, as in the first.

Their scores on test are on the leaderboard, under the team "baselines".

SigLIP 2 is Google's `google/siglip2-so400m-patch14-384` (https://huggingface.co/google/siglip2-so400m-patch14-384), under the Apache License 2.0. HORAE_Minit is Lise Bernard-Leterme and Dominique Stutzmann's model (IRHT), its YOLOv8x trained on subset A (https://zenodo.org/records/17279775), under CC BY 4.0.

## Submissions

One JSON file for the test items, by their `id`: `{id: {"page": page_id, "box": [x, y, w, h]}}`, one answer per item, the box in the page image's pixels. The box may be left out.

`sample_submission.json` gives every test item a random page of its manuscript, with a box over the page's middle: valid, and a floor to beat. The workshop's toolkit scores submissions and sends them to the leaderboard.

## Sources

The descriptions come from RKD's Byvanck database (RKD – Netherlands Institute for Art History, https://rkd.nl), from a selection RKD and Illuminare scribendo prepared for the workshop. The Iconclass labels come from https://iconclass.org.

Train's lines from RKD come from RKD's knowledge graph (https://data.rkd.nl), under ODC-By; their photos are those RKD marks CC0.

Train comes from "Medieval Illuminated Manuscripts": Huis van het Boek & National Library of the Netherlands, The Hague. Source: manuscripts.kb.nl, each illumination's `link`. Its metadata is CC0; its images carry the Public Domain Mark.

The images come from these libraries' digital collections, under their terms:

- Allard Pierson: no terms stated
- Bayerische Staatsbibliothek: https://creativecommons.org/publicdomain/mark/1.0/; Holding institution | Digitized by: München, Bayerische Staatsbibliothek | Bayerische Staatsbibliothek
- Bibliothèque municipale de Lyon: http://creativecommons.org/licenses/by-nc/3.0/deed.fr; Bibliothèque de la Part-Dieu de Lyon
- Bodleian Library (University of Oxford): Photo: © Bodleian Libraries, University of Oxford. Terms of use: CC BY-NC 4.0. For more information, please see https://digital.bodleian.ox.ac.uk/terms/
- Boston Public Library: No known copyright restrictions. No known restrictions on use.
- British Library: https://www.bl.uk/help/how-to-reuse-images-of-unpublished-manuscripts
- Huis van het boek: https://creativecommons.org/licences/by/4.0/; Attribution: eCodicesNL
- Huntington Library (California): For information on use of Digital Library materials, please see Library Rights and Permissions: https://www.huntington.org/library-rights-permissions
- J. Paul Getty Museum: http://creativecommons.org/publicdomain/zero/1.0/; attribution: Images provided here are believed to be in the public domain and are available under CC0 through Getty’s Open Content Program. Texts provided here are © J. Paul Getty Trust, licensed under CC BY 4.0. Terms of use for the Getty logo can be found here.
- KB nationale bibliotheek (Den Haag): http://creativecommons.org/publicdomain/zero/1.0/
- Koninklijke Bibliotheek van België: https://creativecommons.org/publicdomain/zero/1.0/; Attribution: Public domain
- Openbare Bibliotheek Biekorf: https://creativecommons.org/licenses/by/2.0/; Provided by Bruges Public Library
- Rijksprentenkabinet: http://creativecommons.org/publicdomain/mark/1.0/; Images: Rijksmuseum, Amsterdam
- Staatsbibliothek zu Berlin: no terms stated
- Sächsische Landesbibliothek – Staats- und Universitätsbibliothek: Sächsische Landesbibliothek - Staats- und Universitätsbibliothek Dresden Rechteinformationen: Public Domain Mark 1.0
- Universiteitsbibliotheek Gent: Required statement: PUBLIC DOMAIN "This digital work is not subject to any known copyright restrictions, including all related and neighboring rights. You may copy, modify, distribute and perform the work without asking permission, even for commercial purposes."
- Universiteitsbibliotheek Groningen: no terms stated
- Universiteitsbibliotheek Leiden: https://creativecommons.org/publicdomain/mark/1.0/
- Universiteitsbibliotheek Nijmegen: no terms stated
- Universiteitsbibliotheek Utrecht: Attribution: See Library catalog
- Universiteitsbibliotheek Vrije Universiteit Amsterdam: Public Domain
- Universitäts- und Landesbibliothek (Münster): https://creativecommons.org/publicdomain/mark/1.0/deed.de; Univ.- und Landesbibliothek
- Universitäts- und Landesbibliothek Darmstadt: https://creativecommons.org/publicdomain/zero/1.0/; Universitäts- und Landesbibliothek Darmstadt
- Victoria and Albert Museum: https://www.vam.ac.uk/info/va-websites-terms-conditions; ©Victoria and Albert Museum, London
- de Bibliotheek Deventer – Athenaeumbibliotheek: Attribution: Voor vragen over Copyright kunt u contact opnemen met Athenaeumbibliotheek Deventer
- Österreichische Nationalbibliothek: Attribution: Austrian National Library

RKD's photos are RKD's, shared with its permission.

They are shared for the workshop only: please use them there, and do not pass them on.

`checksums.tsv` gives every file's size and SHA-256.
