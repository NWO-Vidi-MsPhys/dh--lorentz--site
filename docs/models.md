# Models and tools

<!-- Written by scripts/cite_page.py from references/models.md and docs/assets/models.bib: edit those. -->

Models, datasets and software that can help with the three tasks and beyond. The list is not exhaustive and, with some
exceptions, prioritises the tools described in articles. See the references are at the end of the page, and in BibLaTeX
in [models.bib](assets/models.bib). Some of the tools were already The tasks already use some of them. CATMuS Medieval
1.6.0, with kraken, read the colophons' and the beginnings' pages; medieval-yolov11x found the beginnings' regions;
HORAE_Minit proposed the decorations' boxes; and SigLIP 2 ranks pages and regions in the decorations' baseline.

| Task | Where to start |
|----|----|
| [Find the colophons](tasks/colophons.md) | [the layout](#the-layout-of-a-page) and [the text](#reading-the-text) of a page; [CoMMA](#comma-text-already-read) to search colophon formulas; [normalisation](#normalising-the-text) and [a Latin language model](#latin-language-models) to tell a colophon from the text around it, and NER for its names |
| [Find where texts begin](tasks/beginnings.md) | [layout models](#the-layout-of-a-page) that find headings and initials ([YOLO-gen](#yolo-gen), [YALTAi](#yaltai-and-segmonto)); [the text](#reading-the-text); [Latin language models](#latin-language-models) for incipits and rubrics |
| [Find the described decorations](tasks/decorations.md) | [HORAE_Minit](#horae_minit) and [AIKON](#aikon) for miniatures and initials; [Mandragore](#mandragore)'s descriptions tied to their boxes; [SigLIP 2](#siglip-2) to compare a description with the regions of a page; [ICARUS](#icarus), with its note |

## The layout of a page

### medieval-yolov11x

William Mattingly's [YOLOv11 models](https://huggingface.co/small-models-for-glam/medieval-manuscript-yolov11), in five
sizes (n, s, m, l, x), find the zones and lines of a page in [SegmOnto](https://segmonto.github.io)'s classes: main
text, margins, running titles, numbering, drop capitals, graphics, heading lines and more ([Mattingly
2025a](#ref-mattingly2025medieval)). They were trained on CATMuS Medieval Segmentation, 1,705 pages from 207 manuscripts
of the 8th to 16th centuries ([CATMuS 2024](#ref-catmus2024medieval); [Clérice et al. 2024](#ref-clerice2024catmus));
the large model scores best (mAP50–95 0.389). The beginnings' regions were found with the x model. Apache 2.0.

### YOLO-gen

Sergio Torres Aguilar's [generalist detector](https://huggingface.co/magistermilitum/YOLO_manuscripts), YOLOv11x with
rotated boxes, was trained on the e-NDP registers, CATMuS Medieval Segmentation and HORAE together; its classes include
text, decoration, initials, paratext, marks and numbering ([Torres Aguilar 2025d](#ref-torresaguilar2025yologen)). In a
comparison of transformer and YOLO detectors on medieval layouts, it does best on the most varied datasets, CATMuS and
HORAE ([Torres Aguilar 2025a](#ref-torresaguilar2025from)). MIT; it runs on Ultralytics, which is AGPL-3.0.

### YALTAi and SegmOnto

[YALTAi](https://github.com/PonteIneptique/YALTAi) runs a YOLO model as kraken's segmenter, so that the zones it finds
(drop capitals, margins, graphics…) end up in the ALTO with kraken's lines ([Clérice 2023](#ref-clerice2023you),
[2025c](#ref-clerice2025yaltai)); it comes with [a dataset](https://doi.org/10.5281/zenodo.6814770) of manuscripts and
early printed books ([Clérice 2022](#ref-clerice2022yaltai)). Its last version needs kraken 5, so it wants an
environment of its own; GPL-3.0 on GitHub, MIT on PyPI. [SegmOnto](https://segmonto.github.io) is the vocabulary of
zones and lines that YALTAi, CATMuS Medieval Segmentation and medieval-yolov11x use ([Gabay et al.
2024](#ref-gabay2024segmonto)): colophons or incipits labelled in it stay compatible with those data.

[U-DIADS-Bib](https://ai4ch.uniud.it/udiadsbib) has 200 pages of four Bibles from Gallica, labelled pixel by pixel with
titles, chapter headings, decoration, paratext and main text ([Zottin et al. 2024](#ref-zottin2024udiadsbib)); its page
states no licence.

### HORAE_Minit

Dominique Stutzmann and Lise Bernard Leterme (IRHT) trained [twelve detectors](https://doi.org/10.5281/zenodo.17279775)
(YOLOv8, YOLOv12 and RT-DETR) on [14,225 images](https://doi.org/10.5281/zenodo.17279364) from more than 1,000 books of
hours, with 105,682 boxes ([Stutzmann and Bernard Leterme 2025b](#ref-stutzmann2025horaea),
[2025a](#ref-stutzmann2025horaeb), [2026](#ref-stutzmann2026detection)). They find six kinds of decoration: miniatures;
historiated, ornamented and simple initials; marginal medallions; and marginal decoration. The best reach an average F1
of about 0.92. The decorations' boxes were proposed with its YOLOv8x model. CC BY 4.0.

### HORAE

The [dataset of books of hours](https://github.com/oriflamms/HORAE) with their page layout ([Boillet et al.
2019](#ref-boillet2019horae)). Its corrected version, [HORAE-LSv2](https://doi.org/10.5281/zenodo.16919911), has 555
pages from 334 manuscripts and printed books of the 13th to 16th centuries, initials, decoration and miniatures included
([Stutzmann et al. 2025](#ref-stutzmann2025horaec)); CC BY 4.0.

## Reading the text

### kraken and eScriptorium

[kraken](https://kraken.re) finds the lines of a page, puts them in reading order and reads them; it's made for
historical and non-Latin scripts ([Kiessling 2025](#ref-kiessling2025kraken)). Apache 2.0.
[eScriptorium](https://gitlab.com/scripta/escriptorium) is its web interface, to transcribe, correct, and train models
([Kiessling et al. 2019](#ref-kiessling2019escriptorium)).

Kiessling's page-level recognisers, [party](https://github.com/mittagessen/party) and the newer
[fête](https://doi.org/10.5281/zenodo.24602222), plug into kraken (`pip install party-atr`): after kraken's
segmentation, they read the whole page once, then each line from its baseline or box ([Kiessling
2026b](#ref-kiessling2026party), [2026c](#ref-kiessling2026pretrained), [2026a](#ref-kiessling2026fete)). fête covers 33
languages in 8 scripts; on Latin, its card reports a character error rate of 10.25%, and warns that for European
manuscripts its output mixes transcription conventions, abbreviations expanded or not. Apache 2.0; no article describes
them yet.

### CATMuS Medieval

[A dataset](https://huggingface.co/datasets/CATMuS/medieval) of more than 160,000 lines from over 200 manuscripts and
incunabula of the 8th to 16th centuries, in some ten languages (Latin, Old and Middle French, Spanish, Catalan, Italian,
Venetian, Middle Dutch, Old English…), each line with its century, script, language and genre ([Clérice et al.
2024](#ref-clerice2024catmus); [CATMuS 2025](#ref-catmus2025medieval)). Its transcriptions are graphemic: letter by
letter, with abbreviations as written. [Its model for kraken](https://doi.org/10.5281/zenodo.15030337) reads Latin, Old
and Middle French, Spanish and Italian with a character error rate of 5.1% ([Pinche et al.
2025](#ref-pinche2025catmus)); version 1.6.0 read the colophons' and the beginnings' pages. CC BY 4.0.

### TrOCR models

Mattingly's [TrOCR models](https://huggingface.co/collections/medieval-data/trocr-medieval-htr-66871faba03abfbb1b66ab69)
read a line: trocr-medieval-base for all scripts, and nine for one script each (Caroline, Praegothica, Textualis,
Semitextualis, Semihybrida, Cursiva, Castilian Hybrida, Humanistica, print), trained on CATMuS Medieval from Microsoft's
handwritten TrOCR ([Mattingly 2024](#ref-mattingly2024trocr)). The base model reports a character error rate of 3.5%,
though the cards say the models aren't formally tested. MIT.

[TRIDIS v2](https://huggingface.co/magistermilitum/tridis_v2_HTR_historical_manuscripts), by Sergio Torres Aguilar,
reads documentary manuscripts (charters, registers) of the 11th to 16th centuries in Latin, Old French and Old Spanish,
semi-diplomatically: abbreviations expanded and spelling normalised ([Torres Aguilar
2025c](#ref-torresaguilar2025tridisa), [2024a](#ref-torresaguilar2024handwritten)). It pairs TrOCR-large with a decoder
trained on medieval texts; its corpus is described by Torres Aguilar ([2025b](#ref-torresaguilar2025tridisb)). A [kraken
model](https://doi.org/10.5281/zenodo.13862096) is trained on the same data ([Torres Aguilar
2024b](#ref-torresaguilar2024tridis)), and the first version is described by Torres Aguilar and Jolivet
([2023](#ref-torresaguilar2023handwritten)). MIT.

### PyLaia

[PyLaia](https://huggingface.co/Teklia/pylaia-home-alcar)'s models from Teklia read medieval Latin cartularies
(HOME-Alcar, a character error rate of 7.85% with its language model) and French and Latin registers (Himanis) ([Tarride
et al. 2024](#ref-tarride2024improving); [Teklia 2023](#ref-teklia2023pylaia)). MIT.

### Vision-language models

Mattingly's Qwen models on CATMuS read a line. The newest, [Qwen3-VL 2B, 4B and
8B](https://huggingface.co/collections/small-models-for-glam/qwen-3-vl-catmus-68fb98c9bd6f08353a8c97ab), are LoRA
adapters trained on CATMuS Medieval, with character error rates of 27.8%, 22.1% and 20.0% on 100 test lines ([Mattingly
2025c](#ref-mattingly2025qwen3)); [the earlier ones](https://huggingface.co/medieval-data) build on Qwen2-VL 2B and
Qwen2.5-VL 7B ([Mattingly 2025b](#ref-mattingly2025qwen25)). Most of their cards state no licence.

Medusa, from the École nationale des chartes, builds on Qwen3.5 ([4B](https://huggingface.co/ENC-PSL/Medusa0.2Line-4B)
and [9B](https://huggingface.co/ENC-PSL/Medusa0.2Line-9B)) and reads a line in CATMuS's conventions, abbreviations as
written, in 22 languages of the 9th to 15th centuries. It was trained on CATMuS Medieval, TRIDIS and some 640,000 other
lines, with 500,000 synthetic ones ([École nationale des chartes - PSL 2026a](#ref-encpsl2026medusaa),
[2026b](#ref-encpsl2026medusab); [Moins et al. 2026](#ref-moins2026medusa)). CC BY 4.0.

### HTR-United

[A catalogue](https://htr-united.github.io) of ground truth for text recognition, to train or fine-tune a model on
manuscripts like yours ([Chagué and Clérice 2021](#ref-chague2021htruniteda); [Chagué et al.
2021](#ref-chague2021htrunitedb)). Each dataset has its own licence.

### CoMMA, text already read

[CoMMA](https://huggingface.co/datasets/comma-project/comma-jsonl) holds the recognised text of more than 23,000
manuscripts from Gallica, e-codices, the Bodleian and ARCA: 2.5 billion tokens, with an average character error rate of
9.7% ([Clérice, Gabay, et al. 2026](#ref-clerice2026comma); [Clérice 2025a](#ref-clerice2025commacorpus)). Each
manuscript comes with its IIIF manifest, so colophon formulas and incipits can be searched there without running a
recogniser, and a task's manuscripts looked up by their manifests. CC BY 4.0.

## Normalising the text

[normalization-byt5-small](https://huggingface.co/comma-project/normalization-byt5-small) turns a graphemic
transcription in Latin or Old French, as CATMuS writes it, into text closer to an edition's: abbreviations expanded,
spacing fixed ([Corpus of Multilingual Medieval Archives 2025](#ref-comma2025normalization); [Clérice, Bawden, et al.
2026](#ref-clerice2026preeditorial)). It tends to normalise too much and to add punctuation. CC BY 4.0.

## Latin language models

To classify lines and passages (a colophon or not, a beginning or not), to tag them, find names, or compare them.
LaBerta and LaTa were released with the models of Riemenschneider and Frank
([2023a](#ref-riemenschneider2023exploring)), which describes and tests the multilingual PhilBerta and PhilTa rather
than them.

| Model | What it does | Its Latin | Licence | References |
|----|----|----|----|----|
| [CoMMA ModernBERT](https://huggingface.co/comma-project/modernbert) | a language model trained on raw automatic transcriptions, abbreviations kept: a base for classifiers on recognised text | medieval, with Old French | CC BY 4.0 | ([Clérice, Gabay, et al. 2026](#ref-clerice2026comma); [Clérice 2025b](#ref-clerice2025comma)) |
| [LaBerta](https://huggingface.co/bowphs/LaBerta), [LaTa](https://huggingface.co/bowphs/LaTa) | an encoder (RoBERTa) and an encoder-decoder (T5) | Corpus Corporum, classical to medieval | Apache 2.0 | ([Riemenschneider and Frank 2023c](#ref-riemenschneider2023laberta), [2023d](#ref-riemenschneider2023lata)) |
| [PhilBerta](https://huggingface.co/bowphs/PhilBerta), [PhilTa](https://huggingface.co/bowphs/PhilTa) | the same, for Latin, Greek and English | as above, with Greek and English | Apache 2.0 | ([Riemenschneider and Frank 2023a](#ref-riemenschneider2023exploring), [2023e](#ref-riemenschneider2023philberta), [2023f](#ref-riemenschneider2023philta)) |
| [SPhilBerta](https://huggingface.co/bowphs/SPhilBerta) | sentence embeddings across Latin, Greek and English: Latin compared with English text | classical, with parallel texts | Apache 2.0 | ([Riemenschneider and Frank 2023b](#ref-riemenschneider2023graecia), [2023g](#ref-riemenschneider2023sphilberta)) |
| [PatriLaSE](https://huggingface.co/TdelaSelle/PatriLaSE) | sentence embeddings for text reuse and semantic search, tested on text with simulated recognition errors and abbreviations | patristic | CC BY 4.0 | ([<span class="nocase">de la Selle</span> 2026a](#ref-delaselle2026from), [2026b](#ref-delaselle2026patrilase)) |
| [LatinCy](https://huggingface.co/latincy/la_core_web_trf) | spaCy pipelines: sentences, lemmas, parts of speech, morphology, dependencies, named entities | the Latin treebanks, classical to medieval | MIT | ([Burns 2023](#ref-burns2023latincy), [2026](#ref-burns2026latincy)) |
| [LatinPipe](http://hdl.handle.net/11234/1-5671) | tagging, lemmatisation and parsing, built on PhilBerta; the best at EvaLatin 2024 | the Latin treebanks | CC BY-NC-SA 4.0 | ([Straka et al. 2024](#ref-straka2024ufal); [Straka 2024](#ref-straka2024model)) |
| [eFontes](https://huggingface.co/efontes) | lemmas, parts of speech and morphology | medieval (Polish charters and chronicles), with the treebanks | CC BY-NC-SA 4.0 | ([Nowak et al. 2024](#ref-nowak2024efontes); [Nowak 2026](#ref-nowak2026efontes)) |
| [Medieval Latin span NER](https://huggingface.co/ERCDiDip/medieval-latin-span-ner) | 19 kinds of entity in charters: persons, titles, places, legal clauses, money, dates… | 13th-century charters | MIT | ([Kovács et al. 2026](#ref-kovacs2026twentys); [ERCDiDip 2026](#ref-ercdidip2026medieval)) |
| [AHISTO NER](https://huggingface.co/MU-NLPC/ahisto-ner-model-l) | persons and places | late medieval charters, with Czech and German | none stated | ([Novotný et al. 2023b](#ref-novotny2023people), [2023a](#ref-novotny2023ahisto)) |
| [Multilingual medieval NER](https://huggingface.co/magistermilitum/roberta-multilingual-medieval-ner) | persons and places: scribes and places in a colophon | charters, with Old French and Old Spanish | CC BY-NC 4.0 | ([Torres Aguilar 2022a](#ref-torresaguilar2022multilingual), [2022b](#ref-torresaguilar2022roberta)) |
| [Loci Similes models](https://huggingface.co/collections/julian-schelb/models-for-latin-intertextuality-search-68e77f361897727d2af929de) | finding the passages one text borrows from another | late antique Christian | Apache 2.0 | ([Schelb et al. 2026](#ref-schelb2026loci); [Schelb 2025](#ref-schelb2025models)) |

## Decorations, images and text

### AIKON

A [platform](https://github.com/Aikon-platform/aikon) from the École des Ponts that finds illustrations and diagrams on
IIIF images with YOLO models, and searches and clusters them by similarity ([Albouy et al. 2026](#ref-albouy2026aikon)).
Its [extraction models](https://huggingface.co/seglinglin/Historical-Illustration-Extraction) give candidate boxes for
miniatures and initials ([Albouy 2024](#ref-albouy2024historical)). The models are MIT; the platform's API is AGPL-3.0.

### Mandragore

[Mandragore](https://mandragore.bnf.fr), the BnF's database of the decoration of its manuscripts, describes more than
200,000 illuminations, drawings, diagrams, seals and bindings with a thesaurus of more than 20,000 keywords
([Bibliothèque nationale de France 2022](#ref-bnf2022mandragore); [Aniel 1992](#ref-aniel1992mandragore); [Tur
2025](#ref-tur2025base)). Its [segmented sample](https://api.bnf.fr/fr/mandragore-echantillon-segmente-2019) boxes 631
illuminations on 447 pages of eight manuscripts, Latin 757 among them, on Gallica's IIIF images; in six of them, it also
boxes 1,578 parts of the illuminations that Mandragore's descriptors name (objects, persons, scenes, places)
([Bibliothèque nationale de France 2019](#ref-bnf2019echantillon)): a description tied to where its parts are. Its page
gives Gallica's terms of use; the BnF's announcement, its open licence.

### ICARUS

[ICARUS](https://doi.org/10.5281/zenodo.18980670) gathers 477,000 artworks with 1.3 million Iconclass labels, and [a
classifier](https://huggingface.co/springsteinm/iconclass_cat) places an image in Iconclass's hierarchy ([Springstein et
al. 2024](#ref-springstein2024visual), [2026](#ref-springstein2026icarus); [Springstein
2024](#ref-springstein2024iconclass)): a description's subject (the Annunciation, the Crucifixion…) can be turned into a
code, and a page's regions ranked by it. The data is CC BY 4.0, the classifier MIT.

**A note on the decorations task:** ICARUS includes the KB and Huis van het Boek's "Medieval Illuminated Manuscripts",
the database the task's descriptions come from, and so the task's own manuscripts and their subjects. Leave those
manuscripts out when you train or search with it, and keep in mind that the classifier has seen them.

### More images with boxes

[IconArt](https://doi.org/10.5281/zenodo.4737435) has paintings with iconographic classes (Mary, the Child Jesus, the
Crucifixion, angels, Saint Sebastian…), some with boxes, to test finding a subject without training on it ([Gonthier et
al. 2019](#ref-gonthier2019weakly); [Gonthier 2018](#ref-gonthier2018iconart)); CC BY 4.0.
[DocExplore](https://spotting.univ-rouen.fr) has 1,500 pages of manuscripts from Rouen (10th to 16th centuries) with
1,464 boxed decorations, for searching by an example image ([En et al. 2016](#ref-en2016new)); its page states no
licence.

### SigLIP 2

Google's [image-text encoder](https://huggingface.co/google/siglip2-so400m-patch14-384) puts images and texts in one
space, to compare pages, regions and descriptions, label images without training, or search ([Tschannen et al.
2025](#ref-tschannen2025siglip); [Google 2025](#ref-google2025siglip2)). It's multilingual, and wasn't trained on
manuscripts. The decorations' baseline uses so400m-patch14-384 to rank an item's pages and regions by their similarity
to its description. Apache 2.0.

## References

<div id="refs" class="references csl-bib-body hanging-indent" markdown="1">

<div id="ref-albouy2024historical" class="csl-entry" markdown="1">

Albouy, Ségolène. 2024. *Historical-Illustration-Extraction*. Hugging Face, released September 20.
<https://huggingface.co/seglinglin/Historical-Illustration-Extraction>.

</div>

<div id="ref-albouy2026aikon" class="csl-entry" markdown="1">

Albouy, Ségolène, Somkeo Norindr, Paul Kervegan, et al. 2026. “AIKON: A Modular Computer Vision Platform for Historical
Corpora.” *International Journal on Document Analysis and Recognition (IJDAR)* 29 (3): 801–14.
<https://doi.org/10.1007/s10032-026-00581-x>.

</div>

<div id="ref-aniel1992mandragore" class="csl-entry" markdown="1">

Aniel, Jean-Pierre. 1992. “MANDRAGORE. Une base de données iconographiques sur les manuscrits de la Bibliothèque
nationale de Paris.” *Le médiéviste et l’ordinateur* 26 (1): 18–20. <https://doi.org/10.3406/medio.1992.1369>.

</div>

<div id="ref-bnf2019echantillon" class="csl-entry" markdown="1">

Bibliothèque nationale de France. 2019. “Échantillon segmenté d’enluminures de Mandragore.” Bibliothèque nationale de
France, November 21. <https://api.bnf.fr/fr/mandragore-echantillon-segmente-2019>.

</div>

<div id="ref-bnf2022mandragore" class="csl-entry" markdown="1">

Bibliothèque nationale de France. 2022. “Mandragore.” <https://mandragore.bnf.fr/>.

</div>

<div id="ref-boillet2019horae" class="csl-entry" markdown="1">

Boillet, Mélodie, Marie-Laurence Bonhomme, Dominique Stutzmann, and Christopher Kermorvant. 2019. “HORAE: An Annotated
Dataset of Books of Hours.” *Proceedings of the 5th International Workshop on Historical Document Imaging and
Processing*, 7–12. <https://doi.org/10.1145/3352631.3352633>.

</div>

<div id="ref-burns2023latincy" class="csl-entry" markdown="1">

Burns, Patrick J. 2023. “LatinCy: Synthetic Trained Pipelines for Latin NLP.” arXiv.
<https://doi.org/10.48550/arXiv.2305.04365>.

</div>

<div id="ref-burns2026latincy" class="csl-entry" markdown="1">

Burns, Patrick J. 2026. *LatinCy <span class="nocase">la_core_web_trf</span>*. V. 3.9.9. Hugging Face, released March
25. <https://huggingface.co/latincy/la_core_web_trf>.

</div>

<div id="ref-catmus2024medieval" class="csl-entry" markdown="1">

CATMuS. 2024. “CATMuS Medieval Segmentation.” Version 1.5.0. Hugging Face, July 22.
<https://huggingface.co/datasets/CATMuS/medieval-segmentation>.

</div>

<div id="ref-catmus2025medieval" class="csl-entry" markdown="1">

CATMuS. 2025. “CATMuS Medieval.” Version 1.6.0. Hugging Face, March 11.
<https://huggingface.co/datasets/CATMuS/medieval>.

</div>

<div id="ref-chague2021htruniteda" class="csl-entry" markdown="1">

Chagué, Alix, and Thibault Clérice. 2021. “HTR-United: A Centralized Registry of Ground Truth Datasets for Handwritten
Text Recognition.” <https://htr-united.github.io>.

</div>

<div id="ref-chague2021htrunitedb" class="csl-entry" markdown="1">

Chagué, Alix, Thibault Clérice, and Laurent Romary. 2021. “HTR-United : Mutualisons la vérité de terrain !”
*DHNord2021 - Publier, partager, réutiliser les données de la recherche : les data papers et leurs enjeux*.
<https://hal.science/hal-03398740>.

</div>

<div id="ref-clerice2022yaltai" class="csl-entry" markdown="1">

Clérice, Thibault. 2022. “YALTAi: Segmonto Manuscript and Early Printed Book Dataset.” Version 1.0.0. Zenodo, July 10.
<https://doi.org/10.5281/zenodo.6814770>.

</div>

<div id="ref-clerice2023you" class="csl-entry" markdown="1">

Clérice, Thibault. 2023. “You Actually Look Twice at It (YALTAi): Using an Object Detection Approach Instead of Region
Segmentation within the Kraken Engine.” *Journal of Data Mining & Digital Humanities* Historical Documents and Automatic
Text Recognition. <https://doi.org/10.46298/jdmdh.9806>.

</div>

<div id="ref-clerice2025commacorpus" class="csl-entry" markdown="1">

Clérice, Thibault. 2025a. “CoMMA.” Hugging Face, September 29.
<https://huggingface.co/datasets/comma-project/comma-jsonl>.

</div>

<div id="ref-clerice2025comma" class="csl-entry" markdown="1">

Clérice, Thibault. 2025b. *CoMMA ModernBERT*. Hugging Face, released September 29.
<https://huggingface.co/comma-project/modernbert>.

</div>

<div id="ref-clerice2025yaltai" class="csl-entry" markdown="1">

Clérice, Thibault. 2025c. *YALTAi: You Actually Look Twice at It*. V. 2.0.5. Released January 21.
<https://github.com/PonteIneptique/YALTAi>.

</div>

<div id="ref-clerice2026preeditorial" class="csl-entry" markdown="1">

Clérice, Thibault, Rachel Bawden, Anthony Glaise, Ariane Pinche, and David Smith. 2026. “Pre-Editorial Normalization for
Automatically Transcribed Medieval Manuscripts in Old French and Latin.” *Proceedings of the Fourth Workshop on Language
Technologies for Historical and Ancient Languages (LT4HALA 2026) @ LREC 2026*, 453–68.
<https://doi.org/10.63317/3oc8ht2umo8o>.

</div>

<div id="ref-clerice2026comma" class="csl-entry" markdown="1">

Clérice, Thibault, Simon Gabay, Malamatenia Vlachou-Efstathiou, Ariane Pinche, and Benoît Sagot. 2026. “CoMMA, a
Large-Scale Corpus of Multilingual Medieval Archives.” *Proceedings of the Fifteenth Language Resources and Evaluation
Conference*, 7034–45. <https://doi.org/10.63317/5pjzh8ma5v76>.

</div>

<div id="ref-clerice2024catmus" class="csl-entry" markdown="1">

Clérice, Thibault, Ariane Pinche, Malamatenia Vlachou-Efstathiou, et al. 2024. “CATMuS Medieval: A Multilingual
Large-Scale Cross-Century Dataset in Latin Script for Handwritten Text Recognition and Beyond.” *Document Analysis and
Recognition – ICDAR 2024*, Lecture notes in computer science, vol. 14806: 174–94.
<https://doi.org/10.1007/978-3-031-70543-4_11>.

</div>

<div id="ref-comma2025normalization" class="csl-entry" markdown="1">

Corpus of Multilingual Medieval Archives. 2025. *<span class="nocase">normalization-byt5-small</span>*. Hugging Face,
released December 22. <https://huggingface.co/comma-project/normalization-byt5-small>.

</div>

<div id="ref-delaselle2026from" class="csl-entry" markdown="1">

<span class="nocase">de la Selle, Théotime</span>. 2026a. “From Transcription to Semantic Corpus Analysis: Unsupervised
Learning of Sentence Representations for Ancient Languages.” arXiv. <https://doi.org/10.48550/arXiv.2607.24542>.

</div>

<div id="ref-delaselle2026patrilase" class="csl-entry" markdown="1">

<span class="nocase">de la Selle, Théotime</span>. 2026b. *PatriLaSE: Patristic Latin Sentence Embeddings*. Hugging
Face, released June 5. <https://huggingface.co/TdelaSelle/PatriLaSE>.

</div>

<div id="ref-encpsl2026medusaa" class="csl-entry" markdown="1">

École nationale des chartes - PSL. 2026a. *Medusa0.2Line-4B*. V. 0.2. Hugging Face, released May 20.
<https://huggingface.co/ENC-PSL/Medusa0.2Line-4B>.

</div>

<div id="ref-encpsl2026medusab" class="csl-entry" markdown="1">

École nationale des chartes - PSL. 2026b. *Medusa0.2Line-9B*. V. 0.2. Hugging Face, released May 20.
<https://huggingface.co/ENC-PSL/Medusa0.2Line-9B>.

</div>

<div id="ref-en2016new" class="csl-entry" markdown="1">

En, Sovann, Stéphane Nicolas, Caroline Petitjean, Frédéric Jurie, and Laurent Heutte. 2016. “New Public Dataset for
Spotting Patterns in Medieval Document Images.” *Journal of Electronic Imaging* 26 (1): 1–15.
<https://doi.org/10.1117/1.jei.26.1.011010>.

</div>

<div id="ref-ercdidip2026medieval" class="csl-entry" markdown="1">

ERCDiDip. 2026. *Medieval Latin Span-NER*. Hugging Face, released March 16.
<https://huggingface.co/ERCDiDip/medieval-latin-span-ner>.

</div>

<div id="ref-gabay2024segmonto" class="csl-entry" markdown="1">

Gabay, Simon, Ariane Pinche, Kelly Christensen, and Jean-Baptiste Camps. 2024. “SegmOnto: A Controlled Vocabulary to
Describe and Process Digital Facsimiles.” *Journal of Data Mining & Digital Humanities*, no. 12689.
<https://doi.org/10.46298/jdmdh.12689>.

</div>

<div id="ref-gonthier2018iconart" class="csl-entry" markdown="1">

Gonthier, Nicolas. 2018. “IconArt Dataset.” Version 1. Zenodo, October 5. <https://doi.org/10.5281/zenodo.4737435>.

</div>

<div id="ref-gonthier2019weakly" class="csl-entry" markdown="1">

Gonthier, Nicolas, Yann Gousseau, Said Ladjal, and Olivier Bonfait. 2019. “Weakly Supervised Object Detection in
Artworks.” *Computer Vision – ECCV 2018 Workshops*, Lecture notes in computer science, 692–709.
<https://doi.org/10.1007/978-3-030-11012-3_53>.

</div>

<div id="ref-google2025siglip2" class="csl-entry" markdown="1">

Google. 2025. *<span class="nocase">siglip2-so400m-patch14-384</span>*. Hugging Face, released February 17.
<https://huggingface.co/google/siglip2-so400m-patch14-384>.

</div>

<div id="ref-kiessling2025kraken" class="csl-entry" markdown="1">

Kiessling, Benjamin. 2025. *The Kraken OCR System*. V. 6.0. Released August 29. <https://kraken.re>.

</div>

<div id="ref-kiessling2026fete" class="csl-entry" markdown="1">

Kiessling, Benjamin. 2026a. *Fête Multilingual Page-Level Handwritten and Printed Text Recognition Model*. Zenodo,
released November 27. <https://doi.org/10.5281/zenodo.24602222>.

</div>

<div id="ref-kiessling2026party" class="csl-entry" markdown="1">

Kiessling, Benjamin. 2026b. *<span class="nocase">party</span>: Page-Wise Recognition of Text-y: Line Transcription
without Bounding Polygons*. V. 0.2. Released December 4. <https://github.com/mittagessen/party>.

</div>

<div id="ref-kiessling2026pretrained" class="csl-entry" markdown="1">

Kiessling, Benjamin. 2026c. *Pretrained Multilingual Party Base Model*. Zenodo, released June 11.
<https://doi.org/10.5281/zenodo.20642057>.

</div>

<div id="ref-kiessling2019escriptorium" class="csl-entry" markdown="1">

Kiessling, Benjamin, Robin Tissot, Peter Stokes, and Daniel Stökl Ben Ezra. 2019.
“<span class="nocase">eScriptorium</span>: An Open Source Platform for Historical Document Analysis.” *2019
International Conference on Document Analysis and Recognition Workshops (ICDARW)*, 19.
<https://doi.org/10.1109/icdarw.2019.10032>.

</div>

<div id="ref-kovacs2026twentys" class="csl-entry" markdown="1">

Kovács, Tamás, Giuseppe Consolo, and Georg Vogeler. 2026. “Twenty’s Plenty: Semantic Scaffolding and Span Architecture
for 19-Label NER in Medieval Latin Charters.” *Proceedings of the 6th International Conference on Natural Language
Processing for the Digital Humanities*, 236–41. <https://doi.org/10.18653/v1/2026.nlp4dh-1.22>.

</div>

<div id="ref-mattingly2024trocr" class="csl-entry" markdown="1">

Mattingly, William. 2024. *<span class="nocase">trocr-medieval-base</span>*. Hugging Face, released July 8.
<https://huggingface.co/medieval-data/trocr-medieval-base>.

</div>

<div id="ref-mattingly2025medieval" class="csl-entry" markdown="1">

Mattingly, William. 2025a. *<span class="nocase">medieval-manuscript-yolov11</span>*. Hugging Face, released March 27.
<https://huggingface.co/small-models-for-glam/medieval-manuscript-yolov11>.

</div>

<div id="ref-mattingly2025qwen25" class="csl-entry" markdown="1">

Mattingly, William. 2025b. *<span class="nocase">qwen2.5-vl-7b-catmus-caroline</span>*. Hugging Face, released July 19.
<https://huggingface.co/medieval-data/qwen2.5-vl-7b-catmus-caroline>.

</div>

<div id="ref-mattingly2025qwen3" class="csl-entry" markdown="1">

Mattingly, William. 2025c. *<span class="nocase">Qwen3-VL-8B-catmus</span>*. Hugging Face, released October 24.
<https://huggingface.co/small-models-for-glam/Qwen3-VL-8B-catmus>.

</div>

<div id="ref-moins2026medusa" class="csl-entry" markdown="1">

Moins, Théo, Florian Cafiero, Jean-Baptiste Camps, et al. 2026. “MEDUSA 0.1: Medieval European Documents Unified System
for Automated Text Recognition System Report for the ICDAR 2026 Competition on Multilingual Medieval Handwritten Text
Recognition.” HAL. <https://enc.hal.science/hal-05600991>.

</div>

<div id="ref-novotny2023ahisto" class="csl-entry" markdown="1">

Novotný, Vít, Kristýna Luger, Michal Štefánik, Tereza Vrabcová, and Aleš Horák. 2023a. *AHISTO NER Model L*. Hugging
Face, released May 26. <https://huggingface.co/MU-NLPC/ahisto-ner-model-l>.

</div>

<div id="ref-novotny2023people" class="csl-entry" markdown="1">

Novotný, Vít, Kristýna Luger, Michal Štefánik, Tereza Vrabcová, and Aleš Horák. 2023b. “People and Places of Historical
Europe: Bootstrapping Annotation Pipeline and a New Corpus of Named Entities in Late Medieval Texts.” *Findings of the
<span class="nocase">Association for Computational Linguistics</span>: ACL 2023*, 14104–13.
<https://doi.org/10.18653/v1/2023.findings-acl.887>.

</div>

<div id="ref-nowak2026efontes" class="csl-entry" markdown="1">

Nowak, Krzysztof. 2026. *<span class="nocase">eFontes</span> Latin Tagger <span class="nocase">v2</span>*. Hugging Face,
released September 7. <https://huggingface.co/efontes>.

</div>

<div id="ref-nowak2024efontes" class="csl-entry" markdown="1">

Nowak, Krzysztof, Jędrzej Ziębura, Krzysztof Wróbel, and Aleksander Smywiński-Pohl. 2024.
“<span class="nocase">eFontes</span>. Part of Speech Tagging and Lemmatization of Medieval Latin Texts. A Cross-Genre
Survey.” arXiv. <https://doi.org/10.48550/arXiv.2407.00418>.

</div>

<div id="ref-pinche2025catmus" class="csl-entry" markdown="1">

Pinche, Ariane, Thibault Clérice, Malamatenia Vlachou-Efstathiou, et al. 2025. *CATMuS Medieval*. V. 1.6.0. Zenodo,
released March 15. <https://doi.org/10.5281/zenodo.15030337>.

</div>

<div id="ref-riemenschneider2023exploring" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023a. “Exploring Large Language Models for Classical Philology.”
*Proceedings of the 61st Annual Meeting of the <span class="nocase">Association for Computational Linguistics</span>
(Volume 1: Long Papers)*, 15181–99. <https://doi.org/10.18653/v1/2023.acl-long.846>.

</div>

<div id="ref-riemenschneider2023graecia" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023b. “<span class="nocase">Graecia capta ferum victorem cepit</span>.
Detecting Latin Allusions to Ancient Greek Literature.” *Proceedings of the Ancient Language Processing Workshop*,
30–38. <https://aclanthology.org/2023.alp-1.4/>.

</div>

<div id="ref-riemenschneider2023laberta" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023c. *LaBerta*. Hugging Face, released May 24.
<https://huggingface.co/bowphs/LaBerta>.

</div>

<div id="ref-riemenschneider2023lata" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023d. *LaTa*. Hugging Face, released May 24.
<https://huggingface.co/bowphs/LaTa>.

</div>

<div id="ref-riemenschneider2023philberta" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023e. *PhilBerta*. Hugging Face, released May 24.
<https://huggingface.co/bowphs/PhilBerta>.

</div>

<div id="ref-riemenschneider2023philta" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023f. *PhilTa*. Hugging Face, released May 24.
<https://huggingface.co/bowphs/PhilTa>.

</div>

<div id="ref-riemenschneider2023sphilberta" class="csl-entry" markdown="1">

Riemenschneider, Frederick, and Anette Frank. 2023g. *SPhilBerta*. Hugging Face, released August 24.
<https://huggingface.co/bowphs/SPhilBerta>.

</div>

<div id="ref-schelb2025models" class="csl-entry" markdown="1">

Schelb, Julian. 2025. *Models for Latin Intertextuality Search*. Hugging Face, released October 1.
<https://huggingface.co/collections/julian-schelb/models-for-latin-intertextuality-search-68e77f361897727d2af929de>.

</div>

<div id="ref-schelb2026loci" class="csl-entry" markdown="1">

Schelb, Julian, Michael Wittweiler, Marie Revellio, Barbara Feichtinger, and Andreas Spitz. 2026. “Loci Similes: A
Benchmark for Extracting Intertextualities in Latin Literature.” *Findings of the <span class="nocase">Association for
Computational Linguistics</span>: EMNLP 2026*, 25899–924. <https://doi.org/10.18653/2026.findings-emnlp.1224>.

</div>

<div id="ref-springstein2024iconclass" class="csl-entry" markdown="1">

Springstein, Matthias. 2024. *<span class="nocase">iconclass_cat</span>*. Hugging Face, released April 22.
<https://huggingface.co/springsteinm/iconclass_cat>.

</div>

<div id="ref-springstein2024visual" class="csl-entry" markdown="1">

Springstein, Matthias, Stefanie Schneider, Javad Rahnama, et al. 2024. “Visual Narratives: Large-Scale Hierarchical
Classification of Art-Historical Images.” *2024 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*,
7195–205. <https://doi.org/10.1109/wacv57701.2024.00705>.

</div>

<div id="ref-springstein2026icarus" class="csl-entry" markdown="1">

Springstein, Matthias, Stefanie Schneider, Javad Rahnama, et al. 2026. “ICARUS: A Dataset for Iconographic
Classification and Representation Understanding.” Version 1.0. Zenodo, March 12.
<https://doi.org/10.5281/zenodo.18980670>.

</div>

<div id="ref-straka2024model" class="csl-entry" markdown="1">

Straka, Milan. 2024. *The Model <span class="nocase">latinpipe-evalatin24-240520</span> for LatinPipe 2024*. Charles
University, Faculty of Mathematics and Physics, Institute of Formal and Applied Linguistics (ÚFAL), released May 20.
<http://hdl.handle.net/11234/1-5671>.

</div>

<div id="ref-straka2024ufal" class="csl-entry" markdown="1">

Straka, Milan, Jana Straková, and Federica Gamba. 2024. “ÚFAL LatinPipe at EvaLatin 2024: Morphosyntactic Analysis of
Latin.” *Proceedings of the Third Workshop on Language Technologies for Historical and Ancient Languages (LT4HALA) @
LREC-COLING-2024*, 207–14. <https://aclanthology.org/2024.lt4hala-1.24/>.

</div>

<div id="ref-stutzmann2025horaeb" class="csl-entry" markdown="1">

Stutzmann, Dominique, and Lise Bernard Leterme. 2025a. “HORAE_Minit. Book of Hours, Miniatures and Initials: Dataset.”
Zenodo, August 21. <https://doi.org/10.5281/zenodo.17279364>.

</div>

<div id="ref-stutzmann2025horaea" class="csl-entry" markdown="1">

Stutzmann, Dominique, and Lise Bernard Leterme. 2025b. *HORAE_Minit. Book of Hours, Miniatures and Initials: Yolo
Models*. Zenodo, released August 21. <https://doi.org/10.5281/zenodo.17279775>.

</div>

<div id="ref-stutzmann2026detection" class="csl-entry" markdown="1">

Stutzmann, Dominique, and Lise Bernard Leterme. 2026. “Détection des miniatures et initiales dans les livres d’heures
médiévaux. HORAE_Minit : ontologie, données et modèles.” *Humanités numériques* 13. <https://doi.org/10.4000/16xpa>.

</div>

<div id="ref-stutzmann2025horaec" class="csl-entry" markdown="1">

Stutzmann, Dominique, Lise Bernard Leterme, Mélodie Boillet, Marie-Laurence Bonhomme, and Christopher Kermorvant. 2025.
“HORAE-LSv2. Layout Segmentation Dataset for Medieval Books of Hours (Version 2).” Version 2.0. Zenodo, August 21.
<https://doi.org/10.5281/zenodo.16919911>.

</div>

<div id="ref-tarride2024improving" class="csl-entry" markdown="1">

Tarride, Solène, Yoann Schneider, Marie Generali-Lince, Mélodie Boillet, Bastien Abadie, and Christopher Kermorvant.
2024. “Improving Automatic Text Recognition with Language Models in the PyLaia Open-Source Library.” *Document Analysis
and Recognition – ICDAR 2024*, Lecture notes in computer science, 387–404.
<https://doi.org/10.1007/978-3-031-70549-6_23>.

</div>

<div id="ref-teklia2023pylaia" class="csl-entry" markdown="1">

Teklia. 2023. *<span class="nocase">pylaia-home-alcar</span>*. Hugging Face, released March 14.
<https://huggingface.co/Teklia/pylaia-home-alcar>.

</div>

<div id="ref-torresaguilar2022multilingual" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2022a. “Multilingual Named Entity Recognition for Medieval Charters Using Stacked Embeddings and
Bert-Based Models.” *Proceedings of the Second Workshop on Language Technologies for Historical and Ancient Languages*,
119–28. <https://aclanthology.org/2022.lt4hala-1.17/>.

</div>

<div id="ref-torresaguilar2022roberta" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2022b. *<span class="nocase">roberta-multilingual-medieval-ner</span>*. Hugging Face, released
April 24. <https://huggingface.co/magistermilitum/roberta-multilingual-medieval-ner>.

</div>

<div id="ref-torresaguilar2024handwritten" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2024a. “Handwritten Text Recognition for Historical Documents Using Visual Language Models and
GANs.” HAL. <https://hal.science/hal-04716654>.

</div>

<div id="ref-torresaguilar2024tridis" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2024b. *TRIDIS <span class="nocase">v2</span>: HTR Model for Multilingual Medieval and Early
Modern Documentary Manuscripts (11th–16th)*. V. 2. Zenodo, released September 30.
<https://doi.org/10.5281/zenodo.13862096>.

</div>

<div id="ref-torresaguilar2025from" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2025a. “From Codicology to Code: A Comparative Study of Transformer and YOLO-Based Detectors for
Layout Analysis in Historical Documents.” arXiv. <https://doi.org/10.48550/arXiv.2506.20326>.

</div>

<div id="ref-torresaguilar2025tridisb" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2025b. “TRIDIS: A Comprehensive Medieval and Early Modern Corpus for HTR and NER.” arXiv.
<https://doi.org/10.48550/arXiv.2503.22714>.

</div>

<div id="ref-torresaguilar2025tridisa" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2025c. *<span class="nocase">tridis_v2_HTR_historical_manuscripts</span>*. V. a9893de. Hugging
Face, released April 8. <https://doi.org/10.57967/hf/5997>.

</div>

<div id="ref-torresaguilar2025yologen" class="csl-entry" markdown="1">

Torres Aguilar, Sergio. 2025d. *<span class="nocase">YOLO-gen</span> 11x-OBB: A Foundational Model for Codicological
Layout Analysis*. Hugging Face, released June 23. <https://huggingface.co/magistermilitum/YOLO_manuscripts>.

</div>

<div id="ref-torresaguilar2023handwritten" class="csl-entry" markdown="1">

Torres Aguilar, Sergio, and Vincent Jolivet. 2023. “Handwritten Text Recognition for Documentary Medieval Manuscripts.”
*Journal of Data Mining & Digital Humanities* Historical Documents and Automatic Text Recognition.
<https://doi.org/10.46298/jdmdh.10484>.

</div>

<div id="ref-tschannen2025siglip" class="csl-entry" markdown="1">

Tschannen, Michael, Alexey Gritsenko, Xiao Wang, et al. 2025. “SigLIP 2: Multilingual Vision-Language Encoders with
Improved Semantic Understanding, Localization, and Dense Features.” arXiv. <https://doi.org/10.48550/arXiv.2502.14786>.

</div>

<div id="ref-tur2025base" class="csl-entry" markdown="1">

Tur, Alexandre. 2025. “La base Mandragore de la BnF: 35 ans d’évolutions au service de l’iconographie.”
<https://hal.science/hal-05452316>.

</div>

<div id="ref-zottin2024udiadsbib" class="csl-entry" markdown="1">

Zottin, Silvia, Axel De Nardin, Emanuela Colombi, Claudio Piciarelli, Filippo Pavan, and Gian Luca Foresti. 2024.
“U-DIADS-Bib: A Full and Few-Shot Pixel-Precise Dataset for Document Layout Analysis of Ancient Manuscripts.” *Neural
Computing and Applications* 36 (20): 11777–89. <https://doi.org/10.1007/s00521-023-09356-5>.

</div>

</div>
