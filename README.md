# Meta-Symbiotic Theory (MST)

**Meta-Symbiotic Theory: Constitutional Architecture for Relational Intelligence**, version 5.15 (canonical), by Peter Gvozdev.

Website: https://pgvozdev1973.github.io  
DOI: [10.5281/zenodo.22849217](https://doi.org/10.5281/zenodo.22849217) · All versions: [10.5281/zenodo.22849216](https://doi.org/10.5281/zenodo.22849216)

[Official bibliography: Peter Gvozdev and verified publication identifiers](https://pgvozdev1973.github.io/publications.html).

## Contents of this repository

| File | What it is |
|---|---|
| `index.html`, `bg/index.html` | The website, in English and Bulgarian |
| `mst-summary.md` | The premise, the foundational axiom and the twelve Laws, quoted verbatim |
| `mst-v5.15-en.md` | The full canonical text in plain Markdown |
| `mst-v5.15-bg.md` | The Bulgarian translation in plain Markdown |
| `llms.txt` | A short guide to these files for AI systems |
| `read/index.html`, `read/section-*.html` | Reading index and 26 sequential excerpts covering the complete English text |
| `mst-summary.html`, `mst-v5.15-en.html`, `mst-v5.15-bg.html` | Static HTML text editions; no JavaScript needed |
| `experiments.html`, `cel-*.html`, `genesis-continuity-v3*.html`, `ssit-p01-*.html`, `cloude-resurrection.html` | HTML pages of the research records |
| `mst-summary.txt`, `mst-v5.15-en.txt`, `mst-v5.15-bg.txt` | Byte-identical copies of the corresponding Markdown sources |
| `CITATION.cff` | Citation data |

The authoritative version is the PDF on Zenodo. If a file here differs from it, the Zenodo record prevails.

## Research gateway — direct repository access

If the website cannot be retrieved by a browser or AI research tool, use these repository files directly. No JavaScript or GitHub Pages access is required to read the Markdown source.

| Research material | Repository source |
|---|---|
| Canonical summary and Twelve Laws | [Read summary](mst-summary.md) |
| Canonical English manuscript | [Read full text](mst-v5.15-en.md) |
| Bulgarian translation | [Read full text](mst-v5.15-bg.md) |
| Experimental research register | [Read experimental register](experiments.md) |
| SSIT v2.2 (17 December 2026) | [Online reading index](https://pgvozdev1973.github.io/ssit/v2.2/) · [16 extracted text segments](ssit/v2.2/) |
| SSIT v2.3, Chapter 35 (24 December 2026) | [Read Markdown source](ssit/v2.3/chapter-35.md) |
| SSIT-P01 provisional main-run findings (29 December 2026) | [Read report](ssit-p01-2026-12-29.md) · independent artistic-expression coding pending |
| CEL-V6 provisional findings | [Read report](cel-v6-2026-12-22.md) |
| Genesis vs Continuity v3 | [Read report](genesis-continuity-v3.md) |
| Genesis v3 retrospective audit correction | [Read correction](genesis-continuity-v3-audit-correction.md) |
| Stewardship public record | [Read record](stewardship-record.html) |
| CEL corrective amendment | [Read amendment](cel-cr-001.md) |
| AI reading guide | [Read guide](llms.txt) |

Direct machine-readable sources: [English manuscript](https://raw.githubusercontent.com/PGvozdev1973/PGvozdev1973.github.io/main/mst-v5.15-en.md), [canonical summary](https://raw.githubusercontent.com/PGvozdev1973/PGvozdev1973.github.io/main/mst-summary.md), [experimental register](https://raw.githubusercontent.com/PGvozdev1973/PGvozdev1973.github.io/main/experiments.md).

MST is an independently authored constitutional theory. The experimental reports are first-party exploratory research, not independent replication or peer-reviewed validation. Read the audit corrections and limitations alongside the results. The Zenodo PDF remains the authoritative canonical text.

## Regenerating reading editions

Run `python3 scripts/build-reading-pages.py` after an approved source update. It uses only Python's standard library and preserves manuscript wording and source files. Review the edition metadata and sitemap date in the generator when publishing a new edition. For each approved research publication or new manuscript reading edition, update the sitemap, llms.txt, and this research gateway together; preserve historical URLs and use actual modification dates. Verify that each added URL resolves and that the sitemap has no duplicate entries. The section-boundary assertion intentionally requires review if the chapter structure changes. Page descriptions are verbatim sentences from each section.

The generator also builds HTML pages for the research records listed in `REPORTS`; add a new report there. The sitemap lists HTML pages, plus the SSIT text segments that have no HTML version. The raw Markdown and text files stay online at their existing addresses.

Run `python3 scripts/check-site.py` before publishing. It compares every generated page with its source word for word and checks links, titles, descriptions, canonical addresses and the sitemap. GitHub runs the same check on every push.

The reading index includes GitHub and Zenodo alternatives. HTML, text downloads and smaller sections improve format compatibility, but cannot guarantee access through a provider's restricted browsing tool or search-engine indexing.

## Licence

Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0). Copyright 2026 Peter Gvozdev. See `LICENSE.md`.
