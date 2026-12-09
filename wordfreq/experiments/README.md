# WordFreq experiment method

The six experiments exercised a course-supplied Go workload in an AWS Academy lab. Each run transferred the same 140-file workload to an unused S3 prefix, allowed S3 notifications to queue work and observed DynamoDB result keys, SQS depth and EC2 capacity.

| Setting | Recorded configuration |
| --- | --- |
| Starting and maximum capacity | One initial worker, maximum four |
| Observation metric | CloudWatch SQS visible messages, 60-second periods |
| Scale-out | At least 10 visible messages in one period. Add one worker, or two for C-04. |
| Scale-in | Zero visible messages for three periods. Remove one worker using the newest-instance termination policy. |
| Cooldown | 120 seconds on each simple scaling policy |

## Timing

Time zero is the recorded copy start. The conservative interval `(lower, upper]` starts at the start of the last incomplete observation and ends at the finish of the first complete verification. The first run's full verification is operator-reported. C-01 used irregular checks, C-02 used roughly minute-spaced checks, and C-03 missed early checks. C-04 through C-06 used paced serial scans. The recorded upper bounds describe verification times. Queue drain and automatic scale-in were separate milestones.

These runs do not estimate variability for every configuration. Baseline repetitions varied, some worker journals were unavailable and the initial workers differed in age and available CPU credits. The medium had two verified processing slots, which makes instance type and application concurrency hard to separate. No cost or throughput claim is inferred from these observations.

## Reproduce the method in an authorised AWS environment

1. Use an authorised copy of the lab workload or an equivalent queue-backed worker with a fixed, documented input corpus. Record the image, region, worker settings and CPU credit mode before the trial.
2. Configure the services in the [measured architecture](../../docs/architecture.md#wordfreq-measured-system). Smoke-test one input and verify its persisted output. Establish an empty queue and a healthy initial worker before each trial.
3. Upload to an unused run prefix and record the copy start in UTC. Take timestamped observations of queue depth, worker capacity and the exact set of expected output keys. Record observation start and finish times when result scans are serial or paginated.
4. Record the last incomplete and first complete scan, peak worker count, queue drain and return to initial capacity. Repeat each treatment with comparable starting conditions and the same observation cadence.

The portfolio package reproduces the local table and documents the AWS method. A live reproduction requires AWS permissions and quotas for S3, SQS, EC2, Auto Scaling, CloudWatch, IAM and DynamoDB, and incurs the account's AWS charges. Learner Lab permissions, instance availability and pricing depend on the environment.
