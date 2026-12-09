# WordFreq

| Folder | What’s inside |
| --- | --- |
| [application](application/README.txt) | Course-supplied Go worker, scripts and configuration reference. |
| [dataset](dataset/) | The extracted numbered work items used in the load tests. |
| [experiments](experiments/README.md) | Experiment method, de-identified results and offline analysis. The [private run ledger](experiments/runs.csv) records settings and source evidence. |
| [automation](automation/) | Lab-specific runner, copy commands, capture tooling and offline tests. |
| [source-archives](source-archives/) | The original ZIPs retained for the material integrity check. |

The [evidence index](../evidence/README.md) links each run to its screenshots, notes and original records. Run `make check` from the repository root to compare the supplied files against the archives. Run `make test-automation` to test the runner without contacting AWS.
