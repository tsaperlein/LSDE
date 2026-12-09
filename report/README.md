# Coursework report

| File or folder | Use |
| --- | --- |
| [Coursework report PDF](coursework-report.pdf) | The main editable report’s current build. |
| [Submitted PDF](submission/submitted-report.pdf) | The byte-identical copy of the file submitted for assessment. |
| [LaTeX source](latex/main.tex) | Main document, with [sections](latex/sections/) and [references](latex/references.bib). |
| [Architecture figures](latex/figures/architecture/) | Diagram PDFs used in the main report alongside their editable Draw.io sources. |
| [Evidence index](../evidence/README.md) | Run screenshots, observations and original captures supporting the report. |
| [Source notes](source-notes.md) | Figure and citation notes for the LaTeX version. |

From the repository root, run `make report` with TeX Live, latexmk and Biber. The working files go into the hidden `report/.build/` directory and the rebuilt PDF goes to `report/coursework-report.pdf`. Run `make report-check` with TeXcount and Python’s `pypdf` installed to check page counts, figure links and word counts with the bibliography included.

The current source builds to 20 pages. With references included, the checker reports 804 words for Part 1 and 2,564 for Part 2, above the respective limits of 800 and 2,500. These checks apply to the LaTeX source in this folder.

The [earlier worksheet and its PDF](../archive/report-template/) are in the private archive.
