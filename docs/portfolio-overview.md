# LSDE cloud systems portfolio

A cloud architecture and performance study from the University of Bristol's Large-Scale Data Engineering coursework. It covers two projects: **SnapChef**, a photo-to-recipe architecture proposal, and **WordFreq**, an AWS queue-backed workload measured under EC2 Auto Scaling.

## SnapChef

The proposed system accepts image uploads, stores the media separately from application state, and runs image analysis asynchronously. This keeps the upload request independent of processing latency and gives the application a place to record status and errors. The design addresses public delivery, private uploads, and processing failures. SnapChef was a design exercise. [Architecture and trade-offs](architecture.md#snapchef-design)

## WordFreq

The course supplied the Go worker. The lab connected S3 uploads to SQS, ran workers on EC2 under systemd, stored word counts in DynamoDB and published completion notifications. The coursework contribution was configuring the lab, observing autoscaling, comparing six runs and proposing a redesign. [Measured architecture](architecture.md#wordfreq-measured-system)

Each run submitted 140 files and started at one worker with a maximum of four. The completion observer checked for the exact set of expected result keys. Time to the first successful full check is an upper bound on processing time.

| Run | EC2 worker | Scale-out step | Conservative completion interval |
| --- | --- | ---: | ---: |
| C-01 | `t2.micro` | +1 | (694, 1118] s |
| C-02 | `t2.micro` | +1 | (788, 848] s |
| C-03 | `t2.micro` | +1 | (767.618, 901.997] s |
| C-04 | `t2.micro` | +2 | (630.006, 782.382] s |
| C-05 | `t2.small` | +1 | (720.005, 885.050] s |
| C-06 | `t2.medium` | +1 | (450.005, 630.588] s |

All six runs recorded a peak of four workers. The medium run had the earliest first verified completion. Its completion interval overlaps the micro +2 trial's interval, and both configurations have a single trial here. Scan cadence, worker warm-up and burst credit state limit cross-run conclusions. Faster or more frequent verification would tighten the bounds but can also add observer load. [Method, evidence limits and replication procedure](../wordfreq/experiments/README.md)

## Run the offline analysis

From the repository root, use Python 3.9 or later.

```sh
python3 wordfreq/experiments/summarize.py
```

The command reads the six de-identified observations, checks their completion bounds and prints the table in Markdown. It requires only the Python standard library. [Results CSV](../wordfreq/experiments/public-results.csv) · [Analysis script](../wordfreq/experiments/summarize.py)

## Attribution

The WordFreq starter application and workload were provided through the University of Bristol module. The portfolio export includes post-submission architecture summaries, de-identified measurements and a local analysis script. It uses no credentials and redistributes no course materials. AI assistance was used to organise and check the repository and prepare this post-submission presentation. The assessed submission and its disclosures are preserved privately.
