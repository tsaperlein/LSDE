# Working in LSDE

Start with the [brief](coursework/Document.pdf) for the assessed requirements and the [FAQ](coursework/FAQ.pdf) for clarifications. The [overview](coursework/Description.pdf) summarizes the assessment. The [interactive guide](coursework/GUIDE.html) is a local checklist. Open the same copy when returning to saved progress. A tick in the checklist records progress; a screenshot or measurement supports a claim in the report.

## What came with the course

| Material | How it fits into the work |
| --- | --- |
| materials/archives/ | Original data.zip and lsde-wordfreq-app.zip. Keep these as the reference copies. On a fresh checkout, restore them here from the OneDrive Coursework folder before running the integrity check. |
| data/ | The extracted load-test inputs. Select the 140 numbered text files. The archive also contains a notebook checkpoint, which accounts for the 141 files reported by the checker. |
| lsde-wordfreq-app/ | The university-supplied Go app. Start with its [setup instructions](../lsde-wordfreq-app/README.txt). The small file in assets/ is for the first functional test. |

The supplied app processes an S3 object through a queue and worker. An upload to the processing bucket triggers an SQS job. An EC2 worker reads the object, computes word frequencies, records results in DynamoDB and sends a result notification. The cmd/worker directory implements the worker, cmd/createTable initializes the table, and cmd/uploads3 handles the test upload and results queue.

The supplied setup.sh installs the lab's Go environment, updates shell profiles, creates the table and builds the worker. Run it on the designated lab instance following the course README. run_worker.sh and run_upload.sh hold lab-specific settings. configure-service.sh and wordfreq.service configure the background worker. Keep the local extracted copy as a baseline and apply the README's configuration steps to the lab copy.

## What was added to the repository

| File | Purpose |
| --- | --- |
| README.md and Makefile | Entry point and two repeatable local commands. Run them from the repository root. |
| scripts/check_materials.py | Powers `make check`. Compares each supplied file's bytes with its ZIP entry, skipping macOS packaging metadata. Lists missing or changed files. Extra local files and live AWS behaviour are outside this check. |
| experiments/runs.csv | One row per measured run. Records the workload, instance type, capacity limits, policy settings, timing, peak workers and evidence filenames. |
| evidence/README.md and evidence/raw/ | Capture instructions and a local home for original screenshots. Use the same run ID in the CSV and filenames. |
| report/main.tex | Combines both parts and the references into one PDF. Sets A4 paper, 11 pt body and footnote text, one-inch margins and a page break before Part 2. |
| report/sections/snapchef.tex and report/sections/wordfreq.tex | Editable sections for your own writing. WordFreq has headings for Tasks A–E. |
| report/figures/ | Reviewed screenshots and your own diagrams for inclusion in the report. The .gitkeep files preserve initially empty directories in Git. |
| .gitignore | Excludes original ZIPs, raw evidence, report builds, submission copies and common local credential files. Raw screenshots live only on the machine unless you back them up separately. |

## A session from start to finish

1. **Choose the task.** For Part 1, work through the seven SnapChef requirements and create your own diagram. For Part 2, use Task A to establish a working WordFreq baseline, B to configure scaling, C to measure it, D to propose a redesign and E to compare two alternatives.
2. **Check the inputs.** Run `make check` with Python 3 available. If it reports a difference, inspect the listed path before restoring anything. A pass verifies the local starter materials. Verify the worker separately using the small test file in the lab.
3. **Capture a run while it happens.** For example, choose the ID `C-01`, enter the actual settings in the CSV, and save a queue screenshot as `evidence/raw/C-01-queue.png`. Record start and finish timestamps with a time zone, the timing boundaries you used, peak workers and any failure. Reuse the same boundaries when comparing runs. Leave unmeasured values blank.
4. **Use the evidence.** Select readable figures, check them for sensitive information, then put the reviewed copies in report/figures/. Link each quantitative claim back to a run. Keep the analysis and submitted diagrams your own, following the brief's AI-use rules.
5. **Build and review.** Run `make report` with latexmk and pdfLaTeX installed. Open report/build/main.pdf and check figure labels, legibility, references, word counts and page limits. Part 1 allows 500–800 words and two A4 pages. Part 2 allows up to 2,500 words and 18 A4 pages. The build checks compilation only.
6. **Hand off clearly.** At the end of a session, record the task, last verified step, relevant run IDs and next open question. For example, “Task C, run C-01. Queue and EC2 screenshots saved. Next, check the scale-in time against the activity history.” This gives a later session a concrete starting point.

## Working with Codex

Tell Codex the task and what kind of help you want. For example, “For Task C, check whether the timestamps and evidence filenames in my CSV agree with my screenshots. Flag missing measurements.” For a report build, ask “Run make report and diagnose the first LaTeX error.” Codex should identify what it actually checked and distinguish local checks from lab observations. Take deployment, submission and publication actions only when requested. Keep credentials out of prompts, tracked sources and screenshots shared for review.
