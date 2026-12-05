# Models and tools

Models, datasets and software that can help with the three tasks and beyond. The list is not exhaustive and, with some exceptions,
prioritises the tools described in articles. See the references are at the end of the page, and in BibLaTeX in [models.bib](assets/models.bib).
Some of the tools were already  The tasks already use some of them. CATMuS Medieval 1.6.0, with kraken, read the colophons' and the beginnings'
pages; medieval-yolov11x found the beginnings' regions; HORAE_Minit proposed the decorations' boxes; and SigLIP 2
ranks pages and regions in the decorations' baseline.

| Task | Where to start |
|---|---|
| [Find the colophons](tasks/colophons.md) | [the layout](#the-layout-of-a-page) and [the text](#reading-the-text) of a page; [CoMMA](#comma-text-already-read) to search colophon formulas; [normalisation](#normalising-the-text) and [a Latin language model](#latin-language-models) to tell a colophon from the text around it, and NER for its names |
| [Find where texts begin](tasks/beginnings.md) | [layout models](#the-layout-of-a-page) that find headings and initials ([YOLO-gen](#yolo-gen), [YALTAi](#yaltai-and-segmonto)); [the text](#reading-the-text); [Latin language models](#latin-language-models) for incipits and rubrics |
| [Find the described decorations](tasks/decorations.md) | [HORAE_Minit](#horae_minit) and [AIKON](#aikon) for miniatures and initials; [Mandragore](#mandragore)'s descriptions tied to their boxes; [SigLIP 2](#siglip-2) to compare a description with the regions of a page; [ICARUS](#icarus), with its note |

## The layout of a page

### medieval-yolov11x

William Mattingly's [YOLOv11 models](https://huggingface.co/small-models-for-glam/medieval-manuscript-yolov11),
in five sizes (n, s, m, l, x), find the zones and lines of a page in [SegmOnto](https://segmonto.github.io)'s
classes: main text, margins, running titles, numbering, drop capitals, graphics, heading lines and more
[@mattingly2025medieval]. They were trained on CATMuS Medieval Segmentation, 1,705 pages from 207 manuscripts of the
8th to 16th centuries [@catmus2024medieval; @clerice2024catmus]; the large model scores best (mAP50–95 0.389). The
beginnings' regions were found with the x model. Apache 2.0.

### YOLO-gen

Sergio Torres Aguilar's [generalist detector](https://huggingface.co/magistermilitum/YOLO_manuscripts), YOLOv11x with
rotated boxes, was trained on the e-NDP registers, CATMuS Medieval Segmentation and HORAE together; its classes
include text, decoration, initials, paratext, marks and numbering [@torresaguilar2025yologen]. In a comparison of
transformer and YOLO detectors on medieval layouts, it does best on the most varied datasets, CATMuS and HORAE
[@torresaguilar2025from]. MIT; it runs on Ultralytics, which is AGPL-3.0.

### YALTAi and SegmOnto

[YALTAi](https://github.com/PonteIneptique/YALTAi) runs a YOLO model as kraken's segmenter, so that the zones it finds
(drop capitals, margins, graphics…) end up in the ALTO with kraken's lines [@clerice2023you; @clerice2025yaltai]; it
comes with [a dataset](https://doi.org/10.5281/zenodo.6814770) of manuscripts and early printed books
[@clerice2022yaltai]. Its last version needs kraken 5, so it wants an environment of its own; GPL-3.0 on GitHub, MIT
on PyPI. [SegmOnto](https://segmonto.github.io) is the vocabulary of zones and lines that YALTAi, CATMuS Medieval
Segmentation and medieval-yolov11x use [@gabay2024segmonto]: colophons or incipits labelled in it stay compatible
with those data.

[U-DIADS-Bib](https://ai4ch.uniud.it/udiadsbib) has 200 pages of four Bibles from Gallica, labelled pixel by pixel
with titles, chapter headings, decoration, paratext and main text [@zottin2024udiadsbib]; its page states no licence.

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

Kiessling's page-level recognisers, [party](https://github.com/mittagessen/party) and the newer
[fête](https://doi.org/10.5281/zenodo.24602222), plug into kraken (`pip install party-atr`): after kraken's
segmentation, they read the whole page once, then each line from its baseline or box [@kiessling2026party;
@kiessling2026pretrained; @kiessling2026fete]. fête covers 33 languages in 8 scripts; on Latin, its card reports a
character error rate of 10.25%, and warns that for European manuscripts its output mixes transcription conventions,
abbreviations expanded or not. Apache 2.0; no article describes them yet.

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

### PyLaia

[PyLaia](https://huggingface.co/Teklia/pylaia-home-alcar)'s models from Teklia read medieval Latin cartularies
(HOME-Alcar, a character error rate of 7.85% with its language model) and French and Latin registers (Himanis)
[@tarride2024improving; @teklia2023pylaia]. MIT.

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

### CoMMA, text already read

[CoMMA](https://huggingface.co/datasets/comma-project/comma-jsonl) holds the recognised text of more than 23,000
manuscripts from Gallica, e-codices, the Bodleian and ARCA: 2.5 billion tokens, with an average character error rate
of 9.7% [@clerice2026comma; @clerice2025commacorpus]. Each manuscript comes with its IIIF manifest, so colophon
formulas and incipits can be searched there without running a recogniser, and a task's manuscripts looked up by
their manifests. CC BY 4.0.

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
| [Multilingual medieval NER](https://huggingface.co/magistermilitum/roberta-multilingual-medieval-ner) | persons and places: scribes and places in a colophon | charters, with Old French and Old Spanish | CC BY-NC 4.0 | [@torresaguilar2022multilingual; @torresaguilar2022roberta] |
| [Loci Similes models](https://huggingface.co/collections/julian-schelb/models-for-latin-intertextuality-search-68e77f361897727d2af929de) | finding the passages one text borrows from another | late antique Christian | Apache 2.0 | [@schelb2026loci; @schelb2025models] |

## Decorations, images and text

### AIKON

A [platform](https://github.com/Aikon-platform/aikon) from the École des Ponts that finds illustrations and diagrams
on IIIF images with YOLO models, and searches and clusters them by similarity [@albouy2026aikon]. Its
[extraction models](https://huggingface.co/seglinglin/Historical-Illustration-Extraction) give candidate boxes for
miniatures and initials [@albouy2024historical]. The models are MIT; the platform's API is AGPL-3.0.

### Mandragore

[Mandragore](https://mandragore.bnf.fr), the BnF's database of the decoration of its manuscripts, describes more than
200,000 illuminations, drawings, diagrams, seals and bindings with a thesaurus of more than 20,000 keywords
[@bnf2022mandragore; @aniel1992mandragore; @tur2025base]. Its
[segmented sample](https://api.bnf.fr/fr/mandragore-echantillon-segmente-2019) boxes 631 illuminations on 447 pages
of eight manuscripts, Latin 757 among them, on Gallica's IIIF images; in six of them, it also boxes 1,578 parts of
the illuminations that Mandragore's descriptors name (objects, persons, scenes, places) [@bnf2019echantillon]: a
description tied to where its parts are. Its page gives Gallica's terms of use; the BnF's announcement, its open
licence.

### ICARUS

[ICARUS](https://doi.org/10.5281/zenodo.18980670) gathers 477,000 artworks with 1.3 million Iconclass labels, and
[a classifier](https://huggingface.co/springsteinm/iconclass_cat) places an image in Iconclass's hierarchy
[@springstein2024visual; @springstein2026icarus; @springstein2024iconclass]: a description's subject (the
Annunciation, the Crucifixion…) can be turned into a code, and a page's regions ranked by it. The data is CC BY 4.0,
the classifier MIT.

**A note on the decorations task:** ICARUS includes the KB and Huis van het Boek's "Medieval Illuminated Manuscripts",
the database the task's descriptions come from, and so the task's own manuscripts and their subjects. Leave those
manuscripts out when you train or search with it, and keep in mind that the classifier has seen them.

### More images with boxes

[IconArt](https://doi.org/10.5281/zenodo.4737435) has paintings with iconographic classes (Mary, the Child Jesus, the
Crucifixion, angels, Saint Sebastian…), some with boxes, to test finding a subject without training on it
[@gonthier2019weakly; @gonthier2018iconart]; CC BY 4.0. [DocExplore](https://spotting.univ-rouen.fr) has 1,500 pages
of manuscripts from Rouen (10th to 16th centuries) with 1,464 boxed decorations, for searching by an example image
[@en2016new]; its page states no licence.

### SigLIP 2

Google's [image-text encoder](https://huggingface.co/google/siglip2-so400m-patch14-384) puts images and texts in one
space, to compare pages, regions and descriptions, label images without training, or search
[@tschannen2025siglip; @google2025siglip2]. It's multilingual, and wasn't trained on manuscripts. The decorations'
baseline uses so400m-patch14-384 to rank an item's pages and regions by their similarity to its description.
Apache 2.0.

## References
