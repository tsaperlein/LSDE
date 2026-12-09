# WordFreq load test results

Every run used 140 files and reached four workers at peak. First verified completion is an upper bound on the processing time.

| Run | Worker | Scale-out step | First verified completion |
| --- | --- | ---: | ---: |
| [C-01 · Baseline](C-01-baseline/README.md) | `t2.micro` | +1 | 1,118 s |
| [C-02 · Baseline repeat](C-02-baseline-repeat/README.md) | `t2.micro` | +1 | 848 s |
| [C-03 · Matched baseline](C-03-matched-baseline/README.md) | `t2.micro` | +1 | 901.997 s |
| [C-04 · Add two workers per action](C-04-two-at-a-time/README.md) | `t2.micro` | +2 | 782.382 s |
| [C-05 · Small workers](C-05-small-workers/README.md) | `t2.small` | +1 | 885.050 s |
| [C-06 · Medium workers](C-06-medium-workers/README.md) | `t2.medium` | +1 | 630.588 s |

[Comparison notes](../reference-notes/Task-C-comparison.md) · [Experiment method](../../wordfreq/experiments/README.md) · [Evidence index](../README.md)
