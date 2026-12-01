# Agentic AI at ICLR, ICML and NeurIPS 2026

[EN](README.md) · [CN](README.zh-CN.md)

Browse **2,210 papers** on agentic AI from ICLR, ICML and NeurIPS 2026. Each paper has a Chinese summary and an official source.

- Browse 14 topics, including memory, multi-agent cooperation, and evaluation. [Browse by topic](catalog.en.md)
- Look up an English title by its first letter. [Browse by venue](papers/README.md) · [ICLR](papers/ICLR/README.md) · [ICML](papers/ICML/README.md) · [NeurIPS](papers/NeurIPS/README.md)
- Find the 42 Chinese summaries based on full papers. [Full-text notes](catalog/full-text.md)
- Compare reported results, evaluation settings, and baselines. [English report](research-report.en.md) · [中文报告](research-report.md)
- Download a spreadsheet to filter by author, title, venue, topic, or reading depth. [English CSV](index.en.csv) · [中文 CSV](index.csv)

## Coverage

The November 30, 2026 snapshot contains **20,904 conference records**. Of the 2,210 papers included, **42 notes draw on the full text and 2,168 on the public abstract**. Full-text notes point to sections, tables or figures for checking reported methods and results.

| Conference | Track | Titles screened | Included | Abstract-based | Full-text |
|---|---|---:|---:|---:|---:|
| ICLR | Main | 5,351 | 515 | 504 | 11 |
| ICML | Main | 6,340 | 643 | 625 | 18 |
| ICML | Position Papers | 212 | 34 | 32 | 2 |
| NeurIPS | Main | 7,894 | 753 | 745 | 8 |
| NeurIPS | Position Papers | 137 | 24 | 24 | 0 |
| NeurIPS | Evaluations & Datasets | 970 | 241 | 238 | 3 |
| **Total** | | **20,904** | **2,210** | **2,168** | **42** |

ICLR records come from its published proceedings. ICML records come from PMLR volume 306, which includes papers published without a conference presentation. The NeurIPS proceedings index had yet to list a 2026 volume on the snapshot date, so the source is the public accepted program. OpenReview identifiers and official cross-references connect duplicate oral, poster and location listings. [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026) · [ICML proceedings](https://proceedings.mlr.press/v306/) · [NeurIPS accepted program](https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json) · [NeurIPS proceedings index](https://proceedings.neurips.cc/)

## How the papers were selected and read

- **Scope.** The collection covers foundation models that choose actions, use tools, observe feedback, update plans, draw on memory or collaborate with people and other agents. It includes research that directly trains, supports or evaluates those capabilities. Embodied work includes vision-language-action models and components tested in closed-loop action. Static reasoning, one-shot retrieval, classical control and multi-agent games qualify when they explicitly address one of these questions. Position paper entries attribute arguments and proposals to their authors.
- **Screening.** Machine-assisted screening covered every title and abstract. Candidate and borderline papers received a further review. Searches also checked terms such as execution feedback, visual grounding, help-seeking and cross-session memory. Samples of initially excluded papers were revisited for each conference, and identified omissions were added. The screening log retains every record so readers can apply a different definition of agentic AI. [Screening log](screening.csv)
- **Depth.** Each summary describes the authors’ research question, method or reported results. Full-text summaries identify the experimental setting and relevant figures, tables or sections. Some NeurIPS notes use a public author manuscript matched by title and authors. Each identifies the version read. Numerical results come from the papers’ original experiments, without independent reruns.
- **Audit.** Checks covered the correspondence between papers and notes, the report’s internal links and the denominators behind numerical claims. Two non-overlapping, stratified samples totaling 90 abstract-based notes were checked against official abstracts. This corrected descriptions of experimental conditions, metrics and wording. The samples balanced venues and topics, so they do not estimate a corpus-wide error rate or the field’s coverage.

## Suggest a correction

Share a paper we missed, a correction, or a broken link. Include the English title or paper ID when available. [Contribution guide](CONTRIBUTING.md) · [Open an issue](https://github.com/KerwinFuyihang/agentic-ai-2026/issues/new/choose)

## Provenance and citation

OpenAI Codex screened the listings, drafted the reading notes and cross-checked samples against the sources. Numerical results come from the cited studies. To cite a result, use the original paper. To cite this collection or its screening record, include the repository URL, commit and snapshot date.
