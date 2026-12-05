# Models and tools

Models, datasets and software that can help with the three tasks: what each does, what it was trained on, its
licence, and where to get it. Most come from research teams and are described in articles, cited here by author and
year; the references are at the end of the page, and in BibLaTeX in [models.bib](assets/models.bib). The licences
are those the models' own pages give: check them before you build on a model.

The tasks already use some of them. CATMuS Medieval 1.6.0, with kraken, read the colophons' and the beginnings'
pages; medieval-yolov11x found the beginnings' regions; HORAE_Minit proposed the decorations' boxes; and SigLIP 2
ranks pages and regions in the decorations' baseline.

| Task | Where to start |
|---|---|
| [Find the colophons](tasks/colophons.md) | [the layout](#the-layout-of-a-page) and [the text](#reading-the-text) of a page; [normalisation](#normalising-the-text) and [a Latin language model](#latin-language-models) to tell a colophon from the text around it |
| [Find where texts begin](tasks/beginnings.md) | [layout models](#the-layout-of-a-page) that find headings and initials; [the text](#reading-the-text); [Latin language models](#latin-language-models) for incipits and rubrics |
| [Find the described decorations](tasks/decorations.md) | [HORAE_Minit](#horae_minit) for miniatures and initials; [SigLIP 2](#siglip-2) to compare a description with the regions of a page |

## The layout of a page

### medieval-yolov11x

William Mattingly's [YOLOv11 models](https://huggingface.co/small-models-for-glam/medieval-manuscript-yolov11),
in five sizes (n, s, m, l, x), find the zones and lines of a page in [SegmOnto](https://segmonto.github.io)'s
classes: main text, margins, running titles, numbering, drop capitals, graphics, heading lines and more
[@mattingly2025medieval]. They were trained on CATMuS Medieval Segmentation, 1,705 pages from 207 manuscripts of the
8th to 16th centuries [@catmus2024medieval; @clerice2024catmus]; the large model scores best (mAP50–95 0.389). The
beginnings' regions were found with the x model. Apache 2.0.

### HORAE_Minit

Dominique Stutzmann and Lise Bernard Leterme (IRHT) trained [twelve detectors](https://doi.org/10.5281/zenodo.17279775)
(YOLOv8, YOLOv12 and RT-DETR) on [14,225 images](https://doi.org/10.5281/zenodo.17279364) from more than 1,000
books of hours, with 105,682 boxes [@stutzmann2025horaea; @stutzmann2025horaeb; @stutzmann2026detection]. They find
six kinds of decoration: miniatures; historiated, ornamented and simple initials; marginal medallions; and marginal
decoration. The best reach an average F1 of about 0.92. The decorations' boxes were proposed with its YOLOv8x model.
CC BY 4.0.

### HORAE

The [dataset of books of hours](https://github.com/oriflamms/HORAE) with their page layout [@boillet2019horae]. Its
corrected version, [HORAE-LSv2](https://doi.org/10.5281/zenodo.16919911), has 555 pages from 334 manuscripts and
printed books of the 13th to 16th centuries, initials, decoration and miniatures included [@stutzmann2025horaec];
CC BY 4.0.

## Reading the text

### kraken and eScriptorium

[kraken](https://kraken.re) finds the lines of a page, puts them in reading order and reads them; it's made for
historical and non-Latin scripts [@kiessling2025kraken]. Apache 2.0. [eScriptorium](https://gitlab.com/scripta/escriptorium)
is its web interface, to transcribe, correct, and train models [@kiessling2019escriptorium].

### CATMuS Medieval

[A dataset](https://huggingface.co/datasets/CATMuS/medieval) of more than 160,000 lines from over 200 manuscripts and
incunabula of the 8th to 16th centuries, in some ten languages (Latin, Old and Middle French, Spanish, Catalan,
Italian, Venetian, Middle Dutch, Old English…), each line with its century, script, language and genre
[@clerice2024catmus; @catmus2025medieval]. Its transcriptions are graphemic: letter by letter, with abbreviations as
written. [Its model for kraken](https://doi.org/10.5281/zenodo.15030337) reads Latin, Old and Middle French, Spanish
and Italian with a character error rate of 5.1% [@pinche2025catmus]; version 1.6.0 read the colophons' and the
beginnings' pages. CC BY 4.0.

### TrOCR models

Mattingly's [TrOCR models](https://huggingface.co/collections/medieval-data/trocr-medieval-htr-66871faba03abfbb1b66ab69)
read a line: trocr-medieval-base for all scripts, and nine for one script each (Caroline, Praegothica, Textualis,
Semitextualis, Semihybrida, Cursiva, Castilian Hybrida, Humanistica, print), trained on CATMuS Medieval from
Microsoft's handwritten TrOCR [@mattingly2024trocr]. The base model reports a character error rate of 3.5%, though
the cards say the models aren't formally tested. MIT.

[TRIDIS v2](https://huggingface.co/magistermilitum/tridis_v2_HTR_historical_manuscripts), by Sergio Torres Aguilar,
reads documentary manuscripts (charters, registers) of the 11th to 16th centuries in Latin, Old French and Old
Spanish, semi-diplomatically: abbreviations expanded and spelling normalised [@torresaguilar2025tridisa;
@torresaguilar2024handwritten]. It pairs TrOCR-large with a decoder trained on medieval texts; its corpus is
described by @torresaguilar2025tridisb. A [kraken model](https://doi.org/10.5281/zenodo.13862096) is trained on the
same data [@torresaguilar2024tridis], and the first version is described by @torresaguilar2023handwritten. MIT.

### Vision-language models

Mattingly's Qwen models on CATMuS read a line. The newest, [Qwen3-VL 2B, 4B and
8B](https://huggingface.co/collections/small-models-for-glam/qwen-3-vl-catmus-68fb98c9bd6f08353a8c97ab), are LoRA
adapters trained on CATMuS Medieval, with character error rates of 27.8%, 22.1% and 20.0% on 100 test lines
[@mattingly2025qwen3]; [the earlier ones](https://huggingface.co/medieval-data) build on Qwen2-VL 2B and Qwen2.5-VL
7B [@mattingly2025qwen25]. Most of their cards state no licence.

Medusa, from the École nationale des chartes, builds on Qwen3.5 ([4B](https://huggingface.co/ENC-PSL/Medusa0.2Line-4B)
and [9B](https://huggingface.co/ENC-PSL/Medusa0.2Line-9B)) and reads a line in CATMuS's conventions, abbreviations as
written, in 22 languages of the 9th to 15th centuries. It was trained on CATMuS Medieval, TRIDIS and some 640,000
other lines, with 500,000 synthetic ones [@encpsl2026medusaa; @encpsl2026medusab; @moins2026medusa]. CC BY 4.0.

### HTR-United

[A catalogue](https://htr-united.github.io) of ground truth for text recognition, to train or fine-tune a model on
manuscripts like yours [@chague2021htruniteda; @chague2021htrunitedb]. Each dataset has its own licence.

## Normalising the text

[normalization-byt5-small](https://huggingface.co/comma-project/normalization-byt5-small) turns a graphemic
transcription in Latin or Old French, as CATMuS writes it, into text closer to an edition's: abbreviations expanded,
spacing fixed [@comma2025normalization; @clerice2026preeditorial]. It tends to normalise too much and to add
punctuation. CC BY 4.0.

## Latin language models

To classify lines and passages (a colophon or not, a beginning or not), to tag them, find names, or compare them.
LaBerta and LaTa were released with the models of @riemenschneider2023exploring, which describes and tests the
multilingual PhilBerta and PhilTa rather than them.

| Model | What it does | Its Latin | Licence | References |
|---|---|---|---|---|
| [CoMMA ModernBERT](https://huggingface.co/comma-project/modernbert) | a language model trained on raw automatic transcriptions, abbreviations kept: a base for classifiers on recognised text | medieval, with Old French | CC BY 4.0 | [@clerice2026comma; @clerice2025comma] |
| [LaBerta](https://huggingface.co/bowphs/LaBerta), [LaTa](https://huggingface.co/bowphs/LaTa) | an encoder (RoBERTa) and an encoder-decoder (T5) | Corpus Corporum, classical to medieval | Apache 2.0 | [@riemenschneider2023laberta; @riemenschneider2023lata] |
| [PhilBerta](https://huggingface.co/bowphs/PhilBerta), [PhilTa](https://huggingface.co/bowphs/PhilTa) | the same, for Latin, Greek and English | as above, with Greek and English | Apache 2.0 | [@riemenschneider2023exploring; @riemenschneider2023philberta; @riemenschneider2023philta] |
| [SPhilBerta](https://huggingface.co/bowphs/SPhilBerta) | sentence embeddings across Latin, Greek and English: Latin compared with English text | classical, with parallel texts | Apache 2.0 | [@riemenschneider2023graecia; @riemenschneider2023sphilberta] |
| [PatriLaSE](https://huggingface.co/TdelaSelle/PatriLaSE) | sentence embeddings for text reuse and semantic search, tested on text with simulated recognition errors and abbreviations | patristic | CC BY 4.0 | [@delaselle2026from; @delaselle2026patrilase] |
| [LatinCy](https://huggingface.co/latincy/la_core_web_trf) | spaCy pipelines: sentences, lemmas, parts of speech, morphology, dependencies, named entities | the Latin treebanks, classical to medieval | MIT | [@burns2023latincy; @burns2026latincy] |
| [LatinPipe](http://hdl.handle.net/11234/1-5671) | tagging, lemmatisation and parsing, built on PhilBerta; the best at EvaLatin 2024 | the Latin treebanks | CC BY-NC-SA 4.0 | [@straka2024ufal; @straka2024model] |
| [eFontes](https://huggingface.co/efontes) | lemmas, parts of speech and morphology | medieval (Polish charters and chronicles), with the treebanks | CC BY-NC-SA 4.0 | [@nowak2024efontes; @nowak2026efontes] |
| [Medieval Latin span NER](https://huggingface.co/ERCDiDip/medieval-latin-span-ner) | 19 kinds of entity in charters: persons, titles, places, legal clauses, money, dates… | 13th-century charters | MIT | [@kovacs2026twentys; @ercdidip2026medieval] |
| [AHISTO NER](https://huggingface.co/MU-NLPC/ahisto-ner-model-l) | persons and places | late medieval charters, with Czech and German | none stated | [@novotny2023people; @novotny2023ahisto] |
| [Loci Similes models](https://huggingface.co/collections/julian-schelb/models-for-latin-intertextuality-search-68e77f361897727d2af929de) | finding the passages one text borrows from another | late antique Christian | Apache 2.0 | [@schelb2026loci; @schelb2025models] |

## Images and text together

### SigLIP 2

Google's [image-text encoder](https://huggingface.co/google/siglip2-so400m-patch14-384) puts images and texts in one
space, to compare pages, regions and descriptions, label images without training, or search
[@tschannen2025siglip; @google2025siglip2]. It's multilingual, and wasn't trained on manuscripts. The decorations'
baseline uses so400m-patch14-384 to rank an item's pages and regions by their similarity to its description.
Apache 2.0.

## References
