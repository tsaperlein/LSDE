# WordFreq evidence

| Where to start | What you’ll find |
| --- | --- |
| [Application and scaling setup](lab-setup/README.md) | Tasks A and B, including the worker, queue, results and scaling policies. |
| [Load test results](load-tests/README.md) | Six runs with settings, recorded completion times and links to screenshots. |
| [Final configuration and cleanup](lab-cleanup/README.md) | Retained scaling configuration, processing-bucket cleanup and session-end records. |
| [Detailed evidence catalogue](evidence-catalogue.md) | Each capture explained in context and linked to the supporting AWS records. |

Each run has `screenshots/` for review, `notes/` for the timeline and limitations, and `original-records/` for original screenshots, exports, logs and preflight captures. Start with the run’s README.

The original checksum manifests are preserved with their captured paths. Run `make check-evidence` from the repository root to check the corresponding files at their current paths. The [relocation ledger](../archive/organisation/project-layout.csv) records the path changes.
