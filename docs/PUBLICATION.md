# LSDE publication review

## Publication decision

Keep the current LSDE GitHub repository private. Its two-commit main branch includes the course-supplied dataset, assessment PDFs and HTML guide, and the adapted WordFreq starter. Removing these paths from a future commit would leave their contents in earlier commits. Local Codex snapshot refs and unreachable Git objects also hold historical working files. A new repository started from the allowlisted portfolio folder is the recommended publication path.

Build the portfolio review folder from the private checkout using a new destination outside this repository:

```sh
python3 scripts/export_portfolio.py ../LSDE-Portfolio
cd ../LSDE-Portfolio
python3 experiments/summarize.py
```

The export contains only the README, architecture notes and rendered-on-GitHub Mermaid source, the experiment method, a de-identified results table, a portable analysis script and ignore rules. No Git metadata is copied. Review those files, confirm publication permissions and the author's preferred attribution, and use a fresh Git repository with the intended public commit email. Verify the exact staged files and initial commit before any push or visibility change. A new export is required after edits.

## Rights and attribution

The University of Bristol Student Agreement requires written consent before sharing university course material publicly. The brief, FAQ, teaching extracts, study guides based on course material, supplied corpus and private lab material stay in the coursework checkout. Confirm with the module team if any original assessment content or additional material should be shared. [University Student Agreement](https://www.bristol.ac.uk/media-library/sites/secretary/documents/student-rules-and-regs/Student-Agreement.pdf)

The bundled WordFreq starter identifies its AWS upstream and retains its Apache-2.0 licence. Confirm rights for the university adaptations and corpus separately from the upstream code. There is no blanket licence for this checkout. Choose a licence for the portfolio only after establishing ownership and any required notices. [AWS WordFreq sample](https://github.com/aws-samples/aws-go-wordfreq-sample) · [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)

The submitted report is preserved byte for byte. Its assessment disclosures travel with that private original. The public-facing writing and diagrams are post-submission summaries.

## Security and privacy findings

| Area | Finding and treatment |
| --- | --- |
| Git history | Ordinary branches and local snapshot refs contain supplied material, personal commit email metadata and local paths. Git object integrity passed. Keep the full checkout and its refs private. |
| Credentials | Pattern checks found the expected private SSH key in the ignored key directory. The AWS access-key and populated secret/session-token patterns used did not match the surveyed text, Git blobs and 458 compressed archive members. The archive scan matched account ARN patterns in 22 members. |
| Runtime records | The runner embeds lab-specific names containing a student identifier. Raw exports contain AWS account/resource identifiers and addresses. The original automation, evidence and lab configuration stay private. |
| Media and documents | Sample OCR confirmed account identifiers in report screenshots. PDF text and document metadata exposed contact or author information, and some images carry EXIF. The portfolio uses text diagrams and aggregates. Source PDFs, screenshots and media are excluded wholesale. |
| Local references | Private study notes reference the authorised OneDrive material. Private evidence and historic build artifacts retain original local paths where those paths are part of their provenance. |
| GitHub state | The default main branch was verified private, with no Actions runs, releases or pull requests returned by the read-only audit. |

## Verification on 9 December 2026

- The before-inventory and relocation ledger account for all 7,011 pre-existing files surveyed outside Git internals and the key directory. All 22 Desktop inputs moved with their original checksums. The submitted PDF copy matches the retained Desktop original.
- The material checker verified 141 dataset entries and 23 WordFreq entries against the original ZIPs. The automation suite passed all 19 mocked tests. The legacy Go smoke test could not resolve dependencies in the local toolchain.
- Both LaTeX variants compiled. The later 20-page build rendered identically to all 20 pages of its previous archived build. The older 9-page template has 16 draft markers and placeholders for two architecture figures. The template checker reports these items. The preserved submitted PDF is a separate file.
- The six run manifests and final-state manifest verified 6,467 entries after three figure filenames were restored. The older C-03 preflight manifest still lists three absent historical captures and a changed macOS Finder metadata file. The newer C-03 live manifest verifies in full.
- The standalone export reproduced the README table from all six observations and passed local link and targeted privacy pattern checks. The documentation scan resolved 1,021 local Markdown and HTML destinations. The portfolio contains no raw lab artifacts. No live AWS calls were executed during validation.
