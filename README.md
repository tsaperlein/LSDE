# LSDE coursework

Read the [shared project guide](docs/PROJECT_GUIDE.md) for the repository layout, experiment workflow and Codex handoffs.

Start with [the assessment brief](docs/coursework/Document.pdf) and [the FAQ](docs/coursework/FAQ.pdf). The [interactive coursework guide](docs/coursework/GUIDE.html) opens locally in a browser. Open the copy in this repository consistently if you use its saved progress.

| Location | What to use it for |
| --- | --- |
| docs/coursework/ | Supplied brief, overview, FAQ and interactive guide |
| materials/archives/ | Original ZIPs retained locally for verification and transfer to the lab |
| lsde-wordfreq-app/ | Supplied WordFreq application. Follow its README.txt for the Learner Lab setup. |
| data/ | 140 numbered text files for the load test. Select the numbered files only. |
| experiments/runs.csv | Record one row per run, including policy settings, timings and evidence filenames. |
| evidence/raw/ | Local screenshots and observations before selecting report figures |
| report/sections/ | Write the SnapChef design and WordFreq Tasks A–E here. |
| report/figures/ | Store your own diagrams and reviewed screenshots here. |

## Local commands

From the repository root, run `make check` to compare the extracted app and dataset against the original ZIPs. This requires Python 3 and both archives in materials/archives/.

Run `make report` to compile the LaTeX draft with latexmk and pdfLaTeX. Open report/build/main.pdf to review it. The initial PDF contains only headings.

## Working through the assessment

1. For Part 1, prepare your own SnapChef diagram and explanation. Allow 500–800 words and at most two A4 pages.
2. For Part 2, use the supplied app as delivered. Capture the working baseline before changing scaling settings. During load tests, connect each run to its screenshots through the run ID. Use those measurements when writing Tasks B and C.
3. Complete the redesign and service comparison for Tasks D and E. Allow at most 2,500 words and 18 A4 pages for Part 2. Include numbered references and keep figures and tables within the page limits.
4. Review the final text-based PDF against the brief and FAQ. Name the final copy with your UoB username. Add the required lab access details only to your private submission copy outside version control.
