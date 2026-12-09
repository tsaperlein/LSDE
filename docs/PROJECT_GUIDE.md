# Working in LSDE

Start at the [project README](../README.md) for the submitted PDF, the current report and the evidence.

## Coursework reference

- [Brief](coursework/Document.pdf), [FAQ](coursework/FAQ.pdf) and [overview](coursework/Description.pdf)
- [Local checklist](coursework/GUIDE.html), [extended execution guide](coursework/execution-guide.html) and [course reference](coursework/LSDE_COURSEWORK_GUIDE.md)
- [Q&A notes](coursework/LSDE_Coursework_QA_Key_Points.md) and [searchable study guide](coursework/study-guide/INDEX.md)

The execution guide moved into this folder. If your browser uses the file path to store progress, import the [saved guide progress](../evidence/guide-progress-backup/execution-guide-progress.json) through the guide’s import control.

## Local workflows

1. **Check the supplied files.** Run `make check` from the repository root. On a fresh checkout, restore the original ZIPs to `wordfreq/source-archives/` from the private OneDrive Coursework folder.
2. **Understand WordFreq.** Read the [WordFreq folder index](../wordfreq/README.md) and the supplied application README. The lab scripts and setup instructions refer to paths on the lab instance and its original ZIP layout.
3. **Review an experiment.** Open the [evidence index](../evidence/README.md), choose a run, and open its summary or screenshots. Use `make check-evidence` to compare the relocated files with the verified source-manifest entries.
4. **Rebuild the report.** Run `make report` or `make report-check`. The [report index](../report/README.md) describes the build output and the separate submitted PDF.

Keep credentials and raw AWS records private. For a potential public release, use the [publication guide](PUBLICATION.md) and the allowlisted export it describes.
