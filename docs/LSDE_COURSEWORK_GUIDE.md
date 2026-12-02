# LSDE coursework validation and course reference

Use the index below to find a task, command, error or service. The task checklists explain what to verify. The [weekly reference](#weekly-reference) gives the lab procedure and slide ranges. The [source text](#searchable-source-text) gives exact wording and PDF page numbers counted from the first page.

## Quick lookup

| Search terms and common questions | Read first | Confirm in |
| --- | --- | --- |
| `194056`, `194057`, Sandbox, Learner Lab, credit, session timeout, instance quota, `UnauthorizedOperation` | [Assessment and lab accounts](#assessment-and-lab-accounts) | [Brief pp. 1, 5, 7](coursework/Document.pdf) · [FAQ pp. 1, 3](coursework/FAQ.pdf) |
| SnapChef, private AI model, global latency, CloudFront, full-stack control, photo and recipe backup, S3 Versioning, 10,000 requests, SNS email | [Part 1 requirements](#part-1--snapchef) | [Brief p. 2](coursework/Document.pdf) · [FAQ p. 3](coursework/FAQ.pdf) |
| Install WordFreq, `wordfreq-dev`, SSH `ubuntu`, `AccessDenied`, instance profile, `file-copied-ev`, bucket notification, SQS queue URLs, `configure-service.sh`, `journalctl`, DynamoDB result | [Task A setup and troubleshooting](#task-a--install-and-verify-wordfreq) | [Brief pp. 3–4](coursework/Document.pdf) · [App setup README](../lsde-wordfreq-app/README.txt) |
| Auto Scaling Group (ASG), launch template, AMI, `ApproximateNumberOfMessagesVisible`, `ApproximateNumberOfMessagesNotVisible`, queue depth, scale out/in, `NewestInstance`, two-minute / 120-second cooldown | [Task B scaling checks](#task-b--implement-and-verify-autoscaling) | [Brief p. 4](coursework/Document.pdf) · [Week 7 scaling practical](#week-7--cost-load-balancing-and-autoscaling-practical) |
| Load test, 140 files, `aws s3 cp`, timing or stopwatch, instance types, five screenshots, run ID, fastest run, backlog per instance, session-end minimum and desired zero | [Task C test and evidence steps](#task-c--run-and-compare-load-tests) | [Brief pp. 4–7](coursework/Document.pdf) · [FAQ pp. 2–3](coursework/FAQ.pdf) · [Run log](../experiments/runs.csv) · [Evidence guide](../evidence/README.md) |
| Task D redesign, Cloud Foundations scope, original app, resilience, backups, PITR, occasional use, access control | [Task D review](#tasks-d-and-e--validate-the-design-discussions) | [Brief p. 5](coursework/Document.pdf) · [Week 9 scope clarification](#week-9--sqs-sns-and-spark) |
| Task E alternatives, EMR, MapReduce, Hadoop, HDFS, Spark, per-file top ten | [Task E review](#tasks-d-and-e--validate-the-design-discussions) | [Brief p. 6](coursework/Document.pdf) · [Week 8 Hadoop](#week-8--mapreduce-hadoop-and-emr) · [Week 9 Spark](#week-9--sqs-sns-and-spark) |
| Deadline, username PDF, word count, page limit, captions, references, screenshots in English, credentials | [Submission checks](#submission-checks) | [Brief pp. 1, 6](coursework/Document.pdf) · [FAQ pp. 1–4](coursework/FAQ.pdf) |
| VPC, CIDR, public/private subnet, IGW, NAT, NACL, security group | [Week 3 VPC practical](#week-3--iam-networking-and-vpc-practical) | [Week 3 lab text](#week-3-lab-text) |
| EC2 Instance Connect, PuTTY, `ec2-user`, `chmod 400`, `Permission denied (publickey)`, HTTP 80, SSH 22, RDP 3389 | [Week 4 EC2 practical](#week-4--ec2-and-ssh-practical) | [Week 4 lab text](#week-4-lab-text) |
| EBS, EFS, S3 ACL, Block Public Access, RDS, `LOAD DATA LOCAL INFILE`, MySQL 3306, `AMZN.csv` | [Week 5 storage and databases](#week-5--storage-databases-and-s3rds-practical) | [Week 5 lab text](#week-5-lab-text) |
| ALB 503, target group health check, `ListBuckets`, `CallCount`, simple scaling alarms | [Week 7 ELB and ASG practical](#week-7--cost-load-balancing-and-autoscaling-practical) | [Week 7 lab text](#week-7-lab-text) |
| Exact Hadoop, PySpark, Jupyter or Boto3 commands | [Command handouts and scripts](#command-handouts-and-script-reference) | [Week and asset inventory](#asset-inventory) |
| Cloud models, availability nines, Well-Architected, DevOps, CI/CD, IaC, ETL, Bokeh, SageMaker | [Weekly reference by topic](#weekly-reference) | [Slides by PDF page](#slides-by-pdf-page) |

### Searching from the repository root

Search the checklists and weekly summaries first to keep repeated slide text out of the results. Replace `SEARCH_TERM` with a task, service, metric or quoted error. The second search lists up to six matches in the full guide with line numbers.

```bash
sed -n '1,/^## Searchable source text$/p' docs/LSDE_COURSEWORK_GUIDE.md | rg -ni -F -m 6 'SEARCH_TERM'
rg -ni -F -m 6 'SEARCH_TERM' docs/LSDE_COURSEWORK_GUIDE.md
```

Use the brief for assessment requirements, the FAQ for clarifications and the weekly labs for procedures. Check [the run log](../experiments/runs.csv) and [raw evidence location](../evidence/README.md) for what actually happened in AWS.

## Assessment and lab accounts

The coursework brief governs assessment. The FAQ clarifies it. Weekly exercises and the WordFreq README supply practical procedures. Its sections labelled “Task A” through “Task L” are setup steps and use a different lettering scheme from assessed Tasks A–E. Course commands below are reference material for the stated lab and assume you substitute your own resource names. Use the guide as a private validation aid. The brief’s Category 2 (Minimal) AI policy requires your own assessed analysis and wording, and bans AI-generated figures. [Brief, pp. 1–6](coursework/Document.pdf) · [FAQ](coursework/FAQ.pdf) · [Overview](coursework/Description.pdf)

| Environment | Use and checks |
| --- | --- |
| Cloud Foundations Sandbox | Weeks 3–5 and Week 7 ALB activity. Use the exercise’s permitted Region and check that temporary resources are removed when done. |
| AWS Academy Learner Lab **194056** | Assessed practical work. Academy → Courses → Learner Lab 194056 → Modules → Launch → Start Lab → green AWS link. Confirm Region, remaining credit and session state before debugging permissions. The brief describes a starting balance of $50, daily balance updates and a maximum of nine running EC2 instances per Region, including ASG workers. Check the lab README for allowed types, services and roles. |
| AWS Academy Learner Lab **194057** | The Week 8 Hadoop and Week 9 SNS/SQS and Spark tutorials specify this account. Marking uses 194056. Week 7’s scaling activity and Week 11’s optional notebook specify Learner Lab. Check the tutorial’s account instructions before creating resources. |

A Learner Lab session lasts about four hours per the FAQ. Resources persist. The brief says running instances stop at session end and restart at the next session. Session CLI credentials expire. If credit is below $10, notify the unit director following the FAQ. For unexpected `UnauthorizedOperation`, confirm the session is active, check the Region and permissions, then try a refreshed or different browser session as the FAQ suggests. The coursework discussion forum and office hours cover general setup and clarification. The FAQ routes submission problems to SEMT Student Enquiries and advises submitting the final version because Blackboard allows one attempt. [Brief, pp. 1, 3, 5, 7](coursework/Document.pdf) · [FAQ, pp. 1, 3](coursework/FAQ.pdf)

## Part 1 — SnapChef

**25%. Design only. 500–800 words and at most two A4 pages.** Validate that the same design accounts for all seven requirements. Points below are review questions for your own architecture. [Brief, p. 2](coursework/Document.pdf) · [FAQ, p. 3](coursework/FAQ.pdf)

| Requirement | What to check in your explanation and diagram | Course lookup |
| --- | --- | --- |
| Low latency and high availability worldwide | Trace the public request from a user to the application. Identify the role of DNS, edge/CDN, Regions, AZs and load balancing where used. Explain which content can be cached, where dynamic requests execute and what happens when a target or AZ fails. Scope any Region-outage claim to the architecture actually drawn. | Weeks 2, 3, 7 |
| Full control of the complete stack | Identify who controls the guest OS, runtime, deployment and updates. Justify the compute model and explain what AWS manages. | Weeks 1, 3, 4 |
| Private structured customer registration data | Trace registration into the data store. Explain the schema choice, access path, security groups, authentication and data protection. Verify which components can reach the store. | Weeks 3, 5 |
| Food-photo uploads and unmodified pretrained AI model | Trace upload, access to the photo, model inference, and return or storage of the recipe, steps and estimated nutrition. Clarify the inputs and output of each component. | Weeks 4, 5 |
| AI endpoint accessible solely by the backend | Trace backend-to-model traffic with its subnet, route and access rules. Check that the public path has no direct route or permitted entry to the model. | Week 3 lab |
| Automatic backups of photos and recipes with earlier-version restore | Identify where both assets are persisted, what creates a recoverable version, what is retained and how someone restores a chosen earlier version. If photos and recipes live in different stores, verify both recovery paths. | Weeks 2, 5 |
| Email when daily requests exceed 10,000 | Define what counts as a request, the daily window and time zone, the aggregate across all serving components, the `> 10000` comparison and the email notification path. Check that the day-boundary behaviour matches the requirement. | Week 7 CloudWatch, Week 9 SNS |

- [ ] Every service in the diagram has a stated purpose. Trace data flow and network flow with labelled arrows, trust boundaries and AZ/subnet placement where relevant.
- [ ] Explain how a photo upload leads to automatic backup and how a previous version is retrieved. Discuss availability, latency, security and cost for the actual service choices.
- [ ] Use your own professionally drawn diagram and descriptions. The brief recommends diagrams.net or equivalent. The FAQ says to focus on AWS Academy material. [Brief, p. 2](coursework/Document.pdf) · [FAQ, p. 3](coursework/FAQ.pdf)

**Backup and alarm terms to look up.** If your design uses S3 Versioning, trace a second upload to the same key, the resulting version IDs, retention of noncurrent versions and recovery of a selected version. Explain how the recipe paired with the photo is recovered. If it uses CloudWatch and SNS, identify the request metric and its scope, the alarm condition and a confirmed email subscription. Check how alarm state changes relate to the required daily email behaviour. [S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) · [CloudWatch alarm notifications](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Notify_Users_Alarm_Changes.html)

## Task A — Install and verify WordFreq

**Pass when an upload produces a job, a top-ten result and a worker service log.** Task A’s report summary should describe service interactions. The supplied Go app and its deliberate 10–20-second processing delay must stay intact. [Brief, pp. 2–4](coursework/Document.pdf) · [WordFreq README](../lsde-wordfreq-app/README.txt)

1. In **194056**, launch the README’s `wordfreq-dev` baseline. The supplied instructions specify Ubuntu Server 26.04 LTS, `t2.micro`, 30 GB gp2, SSH and the `EMR_EC2_DefaultRole` instance profile. Confirm the course AMI and instance type available to you. Create your own `learnerlab-keypair` and keep it private. SSH as `ubuntu` here. The Amazon Linux teaching labs use `ec2-user`.
2. Create the **uploading** and **processing** S3 buckets with distinct names. Create two Standard SQS queues, `wordfreq-jobs` and `wordfreq-results`. Keep bucket names, ARNs and queue URLs straight. The supplied scripts default to `us-east-1`. Put the processing bucket and jobs queue in the same Region. The processing bucket’s `file-copied-ev` notification uses **All object create events** and targets **wordfreq-jobs**. Grant S3 permission to send to that queue. The README uses a broad teaching policy. AWS documents a bucket- and account-scoped destination policy using `aws:SourceArn` and `aws:SourceAccount`. [Event destinations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html) · [Destination permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html)
3. Follow the README’s shell and dependency setup on the **lab instance**. Its diagnostics include `go version`, `aws s3 ls`, `aws s3 cp S3_URI .` and `unzip lsde-wordfreq-app.zip`. Upload the original app ZIP to the uploading bucket, copy it to the instance and unpack it. Run `./setup.sh` from the app directory after making its scripts executable. Check for a successful build and the `wordfreq` DynamoDB table. Set `WORKER_QUEUE_URL` and `WORKER_RESULT_QUEUE_URL` in the lab copy of `run_worker.sh`. [README, setup steps E–G](../lsde-wordfreq-app/README.txt)
4. Start `./run_worker.sh` in the foreground and upload a single supplied text file to the **processing** bucket. Correlate the object key and time with the job and the worker output. Check the DynamoDB result and results notification. If the worker consumes quickly, a jobs queue snapshot can miss the message. Use the log and result as corroboration.
5. Stop the foreground worker with Ctrl+C, run `./configure-service.sh`, and inspect `sudo systemctl status wordfreq` and `sudo journalctl -f -u wordfreq`. Upload a test file again and verify a fresh service log and result. The service can be started or stopped with `sudo systemctl start wordfreq` or `sudo systemctl stop wordfreq`. Check autostart before capturing the worker AMI. Record the AMI and test-object evidence for later comparison. [README, setup steps H–I and AMI notes](../lsde-wordfreq-app/README.txt)

| Symptom | First checks |
| --- | --- |
| SSH timeout or `Permission denied (publickey)` | Running instance, fresh public DNS/IP, correct port 22 path and security group, correct key format and selected key, restrictive key permissions, `ubuntu` username. |
| S3 `AccessDenied` or missing credentials | Confirm instance profile and permissions for the bucket, key and requested action. Distinguish the instance’s role from the S3 event destination queue policy. |
| S3 notification validation fails | Processing-bucket Region, queue ARN, Standard queue, SNS/SQS destination policy and its source scope. A sample S3 test notification alone does not prove that object-created jobs are processed. |
| Object exists and no job is observed | Check processing vs uploading bucket, event type/filter, destination queue and Region. Correlate log and queue metrics for a worker that consumed the job quickly. |
| Job appears and no result is recorded | Check service state and boot logs, queue URLs and Region, source-object read permissions, DynamoDB table/write permission and results queue permission. Check that the manual worker was stopped before comparing service-only behaviour. |

## Task B — Implement and verify autoscaling

**Pass when an ASG-launched worker handles jobs, scale-out and scale-in both occur as configured, and at least one worker remains while live.** Start from the Task A AMI and Week 7’s launch-template and alarm workflow. WordFreq workers pull from SQS. The assessed task does not require an ALB. [Brief, p. 4](coursework/Document.pdf)

1. Check that the AMI contains the configured WordFreq service. Record the launch template version, AMI, type, IAM instance profile, key pair, security group and subnets. Create the ASG and start with minimum and desired capacity of at least one. Leave room under the nine-running-instance regional limit for other EC2 instances. Verify the launched instance can process a test object without a manual start.
2. Choose and explain the performance signal. For example, `AWS/SQS` → `QueueName=wordfreq-jobs` → `ApproximateNumberOfMessagesVisible` represents work waiting for a worker. `ApproximateNumberOfMessagesNotVisible` tracks in-flight messages and `ApproximateAgeOfOldestMessage` tracks waiting age. The result queue is a different signal. CPU may stay low during the artificial delay. Check available metric data before wiring alarms. [AWS SQS metrics](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-available-cloudwatch-metrics.html)
3. Record high and low thresholds, comparator, statistic, period, evaluation periods, datapoints to alarm, missing-data handling and policy action. Verify high demand adds an identical worker, and low demand removes a worker. The coursework calls for the most recently launched worker to be removed. The `NewestInstance` termination policy prioritizes newer instances within the eligible set. AZ balance can take precedence, so check the actual terminated instance ID and launch time. [AWS termination policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html)
4. Verify the **two-minute interval between new launches** using ASG activity timestamps. Week 7 demonstrates a 120-second cooldown for simple scaling. If following that mechanism, check a one-instance scale-out adjustment and the effective policy cooldown. Cooldown applies to simple scaling activity. Manually changed capacity, unhealthy-instance replacement and other policies can behave differently. [AWS scaling cooldowns](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-cooldowns.html)
5. Save the alarm graphs and configuration, ASG activity and EC2 instance IDs with times, plus worker evidence. An `ALARM` state and a policy screenshot show different things from a successful launch or termination. Correlate all three.

For troubleshooting, check ASG activity’s status and cause before changing thresholds. Check missing datapoints, wrong queue dimensions, disabled alarm actions, policy association, min/max bounds, cooldown, lab limits and launch template or service failures. During scale-in, consider whether a worker still has in-flight work even when the visible count reaches zero. Record failures and retries when they affect the results.

## Task C — Run and compare load tests

**Pass when all tests are traceable to actual settings, processing times and AWS evidence, and the comparison explains what drove the results.** The FAQ allows different Task C configurations from Task B and accepts a phone or stopwatch. Keep evidence of the initial Task B configuration before changing it. [Brief, pp. 4–5](coursework/Document.pdf) · [FAQ, pp. 2–3](coursework/FAQ.pdf)

1. Stage all **140 numbered text files** in the uploading bucket. The ZIP includes a notebook checkpoint. Exclude the checkpoint, binary files and the app ZIP. Stop the original `wordfreq-dev` instance. Use ASG workers alone. Confirm the previous workload and queue state, and clear only designated test files or stale test jobs when appropriate to the experiment.
2. Set a run ID (for example `C-01`). Record the actual time zone, source/destination, file count and workload identity, starting backlog and worker count, type and launch template version, min/desired/max, metric settings, scaling adjustments and cooldown. Use the same file set and timing boundaries across comparisons. Record any deviation explicitly. [Run log](../experiments/runs.csv) · [Evidence guide](../evidence/README.md)
3. SSH into an ASG worker and use the brief’s recursive copy to trigger processing. Substitute the two bucket names and verify the destination before running it.

   ```bash
   aws s3 cp s3://UPLOADING_BUCKET s3://PROCESSING_BUCKET --exclude "*" --include "*.txt" --recursive
   ```

4. Note when the copy starts/ends, when backlog rises, alarm transitions, actual launch times, when new workers become functional, last verified completion and scale-in. Define the processing duration with a consistent start and finish. For example, label a duration measured from copy start through the final verified result as end-to-end batch time. Record drain and scale-in times separately. Check in-flight jobs and results before declaring completion. Reused object keys can make old DynamoDB results look current, so tie completion to fresh logs or notifications.
5. Capture the five screenshots required by the brief for the load tests, and include the settings and activity/metrics needed to support your explanation. Use English-language console evidence, readable labels and timestamps, and filenames with run IDs.

   | Evidence | What it verifies |
   | --- | --- |
   | S3 processing-bucket objects | The expected input files were copied. Capture file count or matched set where visible. |
   | SQS jobs queue message status | Work waiting, in flight and draining. Record visible and in-flight counts separately where possible. |
   | ASG instance status | The group’s capacity and worker lifecycle. ASG Activity provides action time and cause. |
   | EC2 launched and terminated instances | Instance IDs, types and actual launch/termination behaviour. Correlate with ASG Activity. |
   | DynamoDB output | The application persisted results. Match keys and corroborate current-run completion. |

6. Compare several allowed instance types and scaling configurations. Isolate one setting at a time where practical. Record every tested configuration and duration and identify the fastest measured run. Discuss time to boot, the artificial per-job wait, peak worker count, backlog and capacity cost where supported. A faster type may yield little gain if artificial waiting dominates. Label that as an interpretation of observations.
7. Remove the test `.txt` objects from the **processing** bucket when testing is complete. Keep Task C settings and functional launch template and policies for marking. The brief separately requires **minimum = 0, desired = 0** at session end. After saving evidence, lower minimum before lowering desired, confirm active capacity falls, and stop unused standalone instances. This session-end state and Task B’s live minimum document different operating states. [Brief, pp. 5–7](coursework/Document.pdf) · [FAQ, p. 2](coursework/FAQ.pdf)

When evaluating target tracking in Task C, AWS describes **backlog per instance** as the waiting jobs divided by `InService` capacity, with the target informed by acceptable queue latency and measured throughput. Record how the policy behaves when capacity is zero or the metric is missing if those states are part of your design. [AWS scaling with SQS](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html)

## Tasks D and E — Validate the design discussions

| Task | Review against the brief |
| --- | --- |
| **D — Optimise the architecture** | Describe a redesign of the existing system using only Cloud Foundations services and features, with the original WordFreq behaviour and code. For resilience, trace how jobs survive worker failure and how replacement workers resume. For long-term backups, identify valuable data, backup/retention and restore paths. For occasional use, explain idle capacity, delayed start, processing and cost. For access control, trace identities, permitted actions and network boundaries across EC2, S3, SQS and DynamoDB. Label the before/after boundaries in your own diagram where it helps. |
| **E — Further improvements** | Identify two distinct processing alternatives from the full LSDE course. For each, explain input placement, partitioning/parallelism, counting, aggregation that preserves the intended output, retries or fault recovery, output persistence and trade-offs versus the current WordFreq workers. Weeks 8 and 9 provide EMR Hadoop MapReduce and Spark workflows to evaluate. Compare like-for-like output semantics, such as top ten words **per file** versus a single count across the whole dataset. Mark performance claims as expected when you have no measurements. |

Both tasks are written design work. Week 11 reiterates that Task D still uses the existing WordFreq application. [Brief, pp. 5–6](coursework/Document.pdf)

If evaluating DynamoDB point-in-time recovery (PITR) for Task D, check the recovery window against the long-term retention requirement. DynamoDB restores to a new table, so explain operational recovery of the data and how the unchanged application would resume using a supported configuration. [DynamoDB backup and restore](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Backup-and-Restore.html)

## Submission checks

- [ ] Course brief deadline **Tuesday 8 December 2026 at 13:00**. Submit the final copy at the LSDE Blackboard assessment point as one text-based PDF named with your UOB username, `username.pdf`. The Week 8 slide’s “13pm” is a typo. Week 11 and the brief agree on 13:00.
- [ ] Part 1 is 500–800 words and at most 2 A4 pages. Part 2 covers every task A–E, at most 2,500 words and 18 A4 pages. Keep figures, tables and references within the stated limits. Figure/table titles and caption descriptions are excluded from the word count. No appendices.
- [ ] Use single spacing, 2.54 cm margins, and at least 11 pt for all text including captions and footnotes. Label and reference each figure/table. Ensure screenshots are in English and text remains legible. Verify you can select/search the PDF text.
- [ ] Cite external material in the text and use a consistent bibliography. The brief calls for a final numbered reference section, while the FAQ allows consistent scholarly styles and says the supplied course material does not need citation for concepts learned in class. A consistent numbered style satisfies the brief’s format. Cite borrowed wording and external material.
- [ ] The brief and FAQ explicitly request the AWS Academy account username and password in the official submission. Handle that requirement only through the university’s designated private submission process. Keep real credentials out of this guide, Git, shared screenshots and chat. Academy login credentials and short-lived AWS CLI credentials serve different purposes.
- [ ] Run `make check` to compare local supplied files against the original ZIPs and `make report` to compile the report when reviewing it. Inspect the built PDF yourself for page counts, text selection and legibility. The local checks do not exercise AWS.

[Brief, pp. 1, 2, 5–8](coursework/Document.pdf) · [FAQ, pp. 1–4](coursework/FAQ.pdf) · [Project guide](PROJECT_GUIDE.md)

## Weekly reference

| Search for | Go to |
| --- | --- |
| AWS Academy, Modules, Knowledge Checks, grades | [Week 0](#week-0--academy-orientation) |
| On-premises, public cloud, hybrid, IaaS/PaaS/SaaS, shared responsibilities | [Week 1](#week-1--cloud-models-and-unit-overview) |
| Region, AZ, edge, CloudFront, Route 53, availability nines, Well-Architected | [Week 2](#week-2--global-infrastructure-and-well-architected) |
| IAM, CIDR, VPC, public/private subnets, internet gateway, NAT, NACL, security group | [Week 3](#week-3--iam-networking-and-vpc-practical) |
| EC2, AMI, Linux, key pair, PuTTY, user data, HTTP, SSH, RDP | [Week 4](#week-4--ec2-and-ssh-practical) |
| EBS, EFS, S3, ACL, IAM instance profile, RDS, MySQL, DynamoDB | [Week 5](#week-5--storage-databases-and-s3rds-practical) |
| Reading week | [Week 6](#week-6--reading-week) |
| ALB, ASG, launch template, CloudWatch, cooldown, scaling, ListBuckets | [Week 7](#week-7--cost-load-balancing-and-autoscaling-practical) |
| MapReduce, Hadoop, HDFS, Hadoop Streaming, EMR, Gutenberg | [Week 8](#week-8--mapreduce-hadoop-and-emr) |
| SQS, SNS, event notifications, Spark, PySpark, airline delays, YARN | [Week 9](#week-9--sqs-sns-and-spark) |
| DevOps, Agile, Waterfall, CI/CD, IaC, lab costs | [Week 10](#week-10--cost-control-report-writing-and-devops) |
| Five Vs, ETL, data lake, data warehouse, SageMaker, Jupyter, Bokeh | [Week 11](#week-11--big-data-sagemaker-and-coursework-wrap-up) |

### Week 0 — Academy orientation

The Academy demo shows the Cloud Foundations course home page, Modules, Knowledge Check grades and teaching support. Week 1 preparation is Introduction and Module 1 (about an hour). Use Blackboard for discussion, the Academy Student Guide for additional detail, and the specified console Labs and Activities for practice. [Slides, pp. 1–4](#week-0-slides--4-pages)

### Week 1 — Cloud models and unit overview

- The unit combines cloud computing and big data. Blackboard hosts unit information, feedback, workshops and support. Cloud Foundations Knowledge Checks, labs and activities are formative. The two-part LSDE report is the summative assessment. Cloud Foundations completion and its badge are separate from the optional certification exam.
- Module order (slide p. 16) is W1 1 (cloud concepts), W2 9 and 3 (architecture/global infrastructure), W3 4 and 5 (security/networking), W4 6 (compute), W5 7 and 8 (storage/databases), W6 reading week, W7 2 and 10 (economics/scaling and monitoring).
- Compare deployment and service models (pp. 19–32). For on-premises vs public cloud, compare hardware ownership and maintenance, capital vs usage-based cost, elasticity, deployment speed, physical control, capacity planning, international reach, internet dependency, customization and disaster recovery. Hybrid combines on-premises and public-cloud resources. IaaS gives the user more responsibility for the OS and application. PaaS shifts more of the runtime/platform to the provider. SaaS delivers the finished application. Revisit the pizza and car analogies when checking who manages each layer.
- Coursework link: justify how the model used for SnapChef meets full-stack control. [Slides, pp. 6–32](#week-1-slides--33-pages) · [On-premises vs cloud image](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 1/on-premise vs cloud.webp>)

### Week 2 — Global infrastructure and Well-Architected

- Slides pp. 2–8 discuss CLF-C02 certification preparation, exam domains, practice tests and the separate exam/voucher question. These are orientation details from the workshop.
- Region choice (pp. 9–17) affects latency, data residency, service availability and cost. Regions contain Availability Zones. Multi-AZ placement isolates many failures within a Region. Cross-Region design addresses a different fault boundary and needs its own data and routing plan. VMs run on hosts through a hypervisor.
- Availability “nines” (pp. 18–19) express the proportion of time the service is usable. Annual downtime estimate is `(1 - availability fraction) × time in a year`. Redundancy and failover affect how component outages reach users. Edge locations and CloudFront illustrate bringing cacheable content closer to users (p. 20).
- The Sandbox activity checks the Region selector, resource Region/AZ and global vs regional service scope (pp. 22–24). IAM and Route 53 illustrate global service scope. Key pairs and Lambda functions require appropriate regional configuration. For S3, distinguish global naming/console view from bucket Region and data placement.
- The Well-Architected Framework (pp. 25–29) covers operational excellence, security, reliability, performance efficiency, cost optimization and sustainability. Check failure recovery and recovery testing, right-sizing and latency, compute/storage/outbound transfer cost, monitoring and cost tools, MFA/encryption/firewalls and efficient resource use.
- Coursework link: validate SnapChef’s worldwide entry point and resilience, and explain the scope and cost of any redundancy in Task D. [Slides](#week-2-slides--31-pages)

### Week 3 — IAM, networking and VPC practical

**Concepts (slides pp. 2–18).** Shared responsibility covers security **of** the cloud and security **in** the cloud. IAM users, groups, roles and policies support authentication and authorization. Policy permissions determine permitted actions. Learner and Sandbox roles can restrict IAM changes. DNS maps names to addresses. Private IPv4 ranges include `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16`. A CIDR prefix fixes network bits. A `/16` contains 65,536 addresses and a `/24` contains 256 before reservations. A VPC spans a Region, with each subnet in one AZ. A route table defines the path. An internet gateway (IGW) supplies internet routing for public subnets. In the exercise, a NAT gateway in a public subnet provides outbound access for private instances. A network ACL filters at subnet level and is stateless. A security group filters at resource/network-interface level and is stateful. Route 53 and CloudFront illustrate DNS and content delivery.

**Sandbox steps (lab steps 1–8).**

1. Use **VPC and more**, prefix `workshop`, IPv4 `10.0.0.0/16`, two AZs, two public and two private subnets, and set all four subnets to `/24`. Select NAT in one AZ, no endpoints, DNS resolution and DNS hostnames enabled. The diagram uses `10.0.0.0/24` and `10.0.1.0/24` public and `10.0.2.0/24` and `10.0.3.0/24` private. Confirm the actual console values.
2. Inspect `workshop-rtb-public` and `workshop-rtb-private`. Compare the target of `0.0.0.0/0` (IGW vs NAT). Create `Web_security_group` in `workshop-vpc` with HTTP TCP 80 from `0.0.0.0/0` for the lab.
3. Launch `My Web Server` in the public subnet and `Test Server` in the private subnet, both Amazon Linux 2023 `t3.micro`, `vockey`, same group and auto-assigned public IPv4 for the experiment. Use the lab’s Apache user data, with different page text for each server. Wait for checks and try each public DNS via plain HTTP.
4. Verify that the public server is reachable. Explain the private server’s failed inbound path even with the same security group and a public IP. Apply the reasoning to the two-AZ web/database design exercise (slides pp. 20–22) and to model/database isolation in SnapChef. When finishing a persistent lab, remove only lab-created resources in dependency order (instances, NAT gateway and associated Elastic IP, VPC and any remaining lab group).

For login-link errors, the slides suggest logging out, refreshing and checking browser cookies and JavaScript. [Slides](#week-3-slides--24-pages) · [VPC lab](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 3/Lab.html>)

### Week 4 — EC2 and SSH practical

- Slides pp. 2–3 distinguish IAM groups within an account from AWS Organizations for multiple accounts and revisit the VPC design. Pages 6–11 compare EC2 VMs, ECS/EKS containers, Lambda functions and Elastic Beanstalk. EC2 purchasing discussion covers On-Demand, Reserved, Spot and Dedicated capacity. Spot suits interruptible jobs. Compare start, stop, reboot and terminate, and Quick Start, My AMIs, Marketplace and community AMIs. An AMI supplies bootable instance configuration. An EBS snapshot captures a volume.
- Sandbox lab: use `First_web_server`, Amazon Linux 2023, `t3.micro`, RSA `key_pair_web_server`, Work VPC/Public Work Public Subnet, auto-assigned public IPv4 and `my_web_server_group`. HTTP uses port 80, SSH port 22. The lab opens both broadly for the exercise. Use narrowly scoped SSH for your own coursework where possible.
- Use the Apache user-data block in the lab, wait for EC2 checks, open the public DNS using `http://` and confirm the page. Try EC2 Instance Connect first. For macOS/Linux OpenSSH, restrict the key with `chmod 400 key_pair_web_server.pem` and use `ssh -i /path/to/key.pem ec2-user@PUBLIC_DNS`. PuTTY uses the `.ppk` key under Connection → SSH → Auth → Credentials, with the public DNS and `ec2-user`. Compare with Ubuntu’s `ubuntu` user in Task A. Week 4 p. 15 covers Windows instances and Remote Desktop (RDP), a separate exercise that uses TCP 3389, an RDP client, the instance’s public DNS and the console’s Get password step.
- In the remote shell, `cd /var/www/html`, run `sudo nano index.html`, edit the heading, save with Ctrl+O, Enter, Ctrl+X, and refresh. For an unchanged page check the on-disk file and browser cache. For key errors check permissions, key format and login user. For timeouts check address, security group and route. HTTP failures can also result from browser HTTPS upgrades or incomplete user data.
- The four silent **Practical Support** recordings are byte-identical across Weeks 4 and 5. Video 1 on each OS shows EC2 launch, key creation, networking, HTTP/SSH rules and user data. Video 2 opens the test page and demonstrates Terminal/OpenSSH or PuTTY login. The links below point to the Week 4 copies. Use the written lab settings and your own keys and endpoint. [Slides](#week-4-slides--16-pages) · [EC2 lab](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Lab/Lab.html>) · [macOS/Linux video 1](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Practical Support/MacOS + Linux (Video 1).mov>) · [macOS/Linux video 2](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Practical Support/MacOS + Linux (Video 2).mov>) · [Windows video 1](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Practical Support/Windows (Video 1).mov>) · [Windows video 2](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Practical Support/Windows (Video 2).mov>)

### Week 5 — Storage, databases and S3/RDS practical

**Storage and database selection (slides pp. 3–26).** EBS is block storage for EC2 and supports snapshots. S3 stores objects by key in buckets and suits media, shared artifacts, backup and data lakes. The slides discuss Glacier for archival storage. EFS is a managed shared file system useful when several EC2 instances need filesystem access. The three scenario answers are S3 for video processing objects, EBS for an EC2-hosted MySQL disk and EFS for shared application files. Relational tables use defined schemas, relationships, keys, indexes and SQL. NoSQL models include key/value, document, graph and in-memory stores. DynamoDB items can have varying attributes. Eventual reads can lag recent writes. Compare with strongly consistent reads when supported and required by the access pattern.

**S3 lab (Activity 1).**

1. Upload the supplied `Bristol.txt` to a unique general-purpose bucket. Check its **Object URL** in an incognito window and observe `AccessDenied`. The exercise disables bucket Block Public Access and enables ACLs for this teaching file. Check again before making the object public. Grant public read by ACL and verify anonymous read, distinct from list/write permission. Optional static hosting uses `index.html` and the bucket **website endpoint**.
2. Start the lab’s `s3-rds-lab` Amazon Linux EC2 instance with no role and compare `aws s3 ls` before/after attaching `EMR_EC2_DefaultRole` (Actions → Security → Modify IAM role). A public object URL and an instance role demonstrate different access paths. Use `aws s3 cp s3://YOUR_BUCKET_NAME/Bristol.txt .`, `cp Bristol.txt Bristol_copy.txt` and `aws s3 cp Bristol_copy.txt s3://YOUR_BUCKET_NAME/`. Check both keys in S3 and the copy’s private default. The cleanup command’s `--dryrun` previews the recursive object list before deletion.

**RDS lab (Activity 2).**

1. Keep `AMZN.csv` in a private bucket. It has 251 data rows, covers 2020-11-09 to 2021-11-05 and has the header `Date,Open,High,Low,Close,Adj Close,Volume`. Copy it onto EC2 using the instance role, then inspect with `ls -lh`, `head -n 5` and `wc -l`.
2. The lab uses Single-AZ MySQL, `db.t4g.micro`, 20 GiB gp3 and self-managed DB credentials in the same Region/VPC as EC2. It disables encryption and automatic backups for the teaching setup. Keep the DB private and verify TCP 3306 access from the EC2 security group. Wait for **Available** and copy the endpoint hostname.
3. The handout shows SSH local forwarding `-L 3306:RDS_ENDPOINT:3306` for a client on your computer. The lab also shows the EC2-side client path: install `mariadb105` on EC2, then use `mysql -h RDS_ENDPOINT -P 3306 -u RDS_USER -p`. A MySQL client running on EC2 uses the private RDS endpoint directly.
4. At the SQL prompt, `CREATE DATABASE`, `USE` and `CREATE TABLE` with `date DATE PRIMARY KEY` and the six numeric fields in CSV order. `LOAD DATA LOCAL INFILE 'AMZN.csv'` uses the filesystem of the machine running the MySQL client, comma separation, optional quotes and `IGNORE 1 LINES`. Check that LOCAL INFILE is allowed if the load is rejected. Validate row count, date and value formats. Query and update an existing date such as `2021-10-15` and read it back. Duplicate dates conflict with the primary key on re-import. Check endpoint/port/SG for timeouts and DB login for SQL access errors.
5. Close the client/tunnel, delete the disposable lab DB, terminate lab EC2, empty/delete lab buckets and end the Sandbox. For coursework, the exercise supports storage, instance roles and private data paths. SnapChef and WordFreq Task D have separate backup requirements. [Slides](#week-5-slides--31-pages) · [S3/RDS lab](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 5/Lab.html>) · [AMZN.csv](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 5/AMZN.csv>) · [Bristol.txt](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 5/Bristol.txt>)

### Week 6 — Reading week

Week 1 p. 16 lists Week 6 as Reading Week. The supplied folder has no separate Week 6 materials. [Week 1 slides](#week-1-slides--33-pages)

### Week 7 — Cost, load balancing and autoscaling practical

**Concepts (slides pp. 7–22).** Total cost of ownership (TCO) covers direct and indirect cost. Cloud cost drivers include compute, storage and outbound transfer. An ALB spreads HTTP traffic to healthy registered targets. For the ASG distinguish min, desired, actual and max size. Scaling options include manual, scheduled, dynamic and predictive. Dynamic options discussed include simple scaling (adjustment plus cooldown), step scaling (different adjustment sizes per breach band) and target tracking (policy maintains a target). CloudWatch metrics have dimensions, timestamps, statistics and periods. Alarms add comparison, evaluation windows, datapoints to alarm and actions. The lecture’s termination-policy example should not be read as current AWS default behaviour. Evaluate the policy needed for Task B against AWS docs and observed events. [AWS termination policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html)

**Activity 1, ALB in Sandbox.** In `us-east-1` launch `webserver-1` and `webserver-2`, Amazon Linux 2023 `t3.micro`, `vockey`, default VPC subnets in `us-east-1a` and `us-east-1b`. User data serves two distinct Apache messages. Test both directly over HTTP. Create `MyELBGroup`, Instance targets, HTTP 80, health check `/`, and register both. Create internet-facing IPv4 ALB `MyELB` in both AZs. Use HTTP 80 listener forwarding to the target group, with the appropriate security group path. Check **Active** and **Healthy**, test the ALB DNS, then stop one target and watch health checks and routing to the remaining target. Refreshing may yield the same server multiple times. For 503, check registered healthy targets and ALB-to-instance access.

**Activity 2, ASG in Learner Lab.**

1. Launch a source Amazon Linux 2023 `t3.micro` with your key, SSH and `EMR_EC2_DefaultRole`. Build `AS_activity_img` and wait until Available. Create `AS_template` from the AMI with the same role, group and key, and enable detailed monitoring. Create `my-activity-ASG` (use the group name you actually chose), default VPC, four lab subnets, no load balancer, group metrics enabled, desired/min/max **2/2/4**. Check the two workers.
2. Upload `call_S3_10_times_per_min.py` and `call_S3_1_time_per_min.py` to a private bucket and copy them to the source host. Both are present in Week 7 despite the caveat in the lab. They use Boto3 `list_buckets()` with sleeps of six or sixty seconds. `ListBuckets` is account-level. The bucket distributes scripts. Confirm the **CallCount / ListBuckets** metric and permissions before creating alarms. The calls alone do not create the specified alarm metric. The lab suggests a CloudTrail/Logs metric filter or a custom metric if needed and permitted.
3. Lab alarms are **Sum**, one-minute period, **1 of 1**, high `> 6`, low `< 2`. Names are `S3CallCount-AlarmHigh-AddCapacity` and `S3CallCount-AlarmLow-RemoveCapacity`. Attach simple scaling policies `S3CallCount-AddCapacity` (+1) and `S3CallCount-RemoveCapacity` (−1), each with 120-second cooldown. Install Python and Boto3 on the lab source host as shown in the handout. Run high-rate, observe metric/ALARM/ASG activity/EC2, stop with Ctrl+C, then run low-rate. Verify scale-out to at most four and scale-in to at least two if metrics and policies are functioning.
4. Stop scripts and remove the lab ASG before terminating its managed instances. Remove source/web instances and lab ALB/target group, template, AMI and associated lab snapshots, alarms/metrics and script bucket, as applicable. For WordFreq use the Task B/C workflow and queue metrics. Keep coursework configuration available for marking.

[Slides](#week-7-slides--27-pages) · [ELB/ASG lab](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/Lab.html>) · [High-rate script](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/call_S3_10_times_per_min.py>) · [Low-rate script](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/call_S3_1_time_per_min.py>)

### Week 8 — MapReduce, Hadoop and EMR

- MapReduce splits data processing, maps input to key/value pairs, groups intermediate values by key and reduces them. HDFS distributes file blocks and supports scalable batch workloads. EMR manages clusters for frameworks such as Hadoop and Spark. Disk-based materialization and cluster startup/operation affect latency and cost. A worker node processes assigned work. A shard is a subdivision of data.
- In **194057**, the slides use `emr-7.11.0`, `m4.large` and an EC2 key pair. Wait for **Waiting**, permit SSH from **My IP** on the primary node group, and connect as `hadoop` at the primary public DNS. If your IP changes, review the inbound rule. Use the command handout for exact command spacing.
- Create `books-input`, download Gutenberg text files (IDs 1000–1400), verify file sizes and total bytes. Write the mapper (split, remove punctuation, lowercase, emit word and count 1) and reducer (add counts per word). Validate using `printf 'I love Hadoop\n Do you love Hadoop?' | ./mapper.py | ./reducer.py`. Expect `love` and `hadoop` twice each and `i`, `do` and `you` once each.
- Load input using `hdfs dfs -mkdir books-input` and `hdfs dfs -put books-input/**.txt books-input`. Locate the Hadoop Streaming JAR and submit with `-files mapper.py,reducer.py`, `-mapper`, `-reducer`, input `books-input` and output `books-output`. Check HDFS first if a path already exists or the input copy failed. Read `part-00000`, copy output with `hdfs dfs -get` or merge with `hdfs dfs -getmerge books-output/part-* ~/books-output.txt`. Optional challenge uses S3 inputs and outputs for persistence after cluster termination. Spot-check counts rather than assuming all Gutenberg IDs were successfully downloaded. Terminate the tutorial cluster at the end.
- Coursework link: evaluate this processing model for Task E and account for the difference between corpus-wide counting in the tutorial and per-file results in WordFreq. [Slides](#week-8-slides--39-pages) · [Hadoop command handout](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 8/hadoop-cmds.txt>)

### Week 9 — SQS, SNS and Spark

**SQS/SNS activity (slides pp. 4–13, 194057).** Queues buffer work and separate producers from consumers. SNS publishes notifications to subscribers. Create Standard SQS `WorkQueue1` and Standard SNS `WorkNotification`, subscribe the queue via Amazon SQS with raw message delivery selected, and configure a unique bucket’s all-object-create notification `worker-ev` to the topic. Confirm the topic and queue policies permit the intended event path. The teaching slides demonstrate broad policies. Distinguish the S3 validation test event from a new text-file event. Check payload and queue message status, then clean up the test topic, queue and bucket. WordFreq Task A uses the direct **S3 → SQS jobs** flow from its brief. The tutorial demonstrates **S3 → SNS → SQS**.

**Spark activity (slides pp. 14–34, 194057).**

1. The lab dataset is `airline.csv` (about 6 GB, described in slides as 121 million records covering 1987–2008). Upload it to S3 and confirm completion. Configure EMR with Spark, `m4.large` primary/core, two core instances and no task group, the lab’s roles and a key pair. Wait for **Waiting** and SSH as `hadoop` to the primary node.
2. Start `pyspark --master yarn --jars /usr/lib/hadoop/hadoop-aws.jar` from the handout, load the S3 URI using `SQLContext(sc)`, CSV header and schema inference, and inspect `df.printSchema()`. Use the handout’s `com.databricks.spark.csv` reader syntax for the tutorial.
3. Cast `DepDelay` to float, select `Year` and `DepDelay`, group by `Year`, average, then use `.show(10)` to inspect ten rows. That does not rank or order years. Verify schema, nulls and units. Write `mean-annual-delay` as CSV to HDFS, exit the PySpark shell, list part files and use `hdfs dfs -getmerge` to create `~/mean-annual-delay.csv`.
4. Optional challenge groups `ArrDelay` by `Year` and `Month`. Ordering chronologically uses those keys. Ordering by magnitude uses `avg(ArrDelay)`. Terminate the tutorial cluster and remove temporary dataset copies.
5. Coursework link: the Spark workflow demonstrates parallel transformations and actions for Task E. Week 9 p. 2 suggests flexibility for mentioning a few out-of-course services in Task D. The written brief explicitly restricts Task D to Cloud Foundations services and features, so use the brief’s stricter scope.

[Slides](#week-9-slides--35-pages) · [Spark command handout](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 9/spark-cmds.txt>) · [Airline dataset](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 9/airline.csv>)

### Week 10 — Cost control, report writing and DevOps

- Credit and cleanup (pp. 2–3). Stop or terminate unneeded EC2 and EMR resources as appropriate, remove large temporary S3 files, check RDS, NAT gateways and VPC endpoints, and set ASG desired and minimum capacity to zero at session end. The workshop distinguishes keeping configurations from paying for idle infrastructure. Check active resources and remaining credit.
- Report writing (pp. 4–5). Use clear headings, captions, in-text figure references, citations and evidence tied to claims. Validate against the brief and FAQ for page and word limits, formatting and references.
- DevOps and Agile (pp. 6–9). Compare Waterfall phase handoffs with iterative Agile delivery. DevOps themes are cross-functional ownership, frequent integration and delivery (CI/CD), feedback and reliable releases, and reproducible environments through infrastructure as code (IaC). Apply reproducibility to how you record AMI/template versions, run settings and observed outcomes. [Slides](#week-10-slides--10-pages)

### Week 11 — Big data, SageMaker and coursework wrap-up

- Big data concepts (pp. 2–4). The five Vs are volume, velocity, variety, veracity and value. The slides use a large-data size illustration. Processing difficulty also depends on shape, quality and speed. Ingestion paths include transactional data, files and streams. ETL means extract, transform, load. A data warehouse serves structured analytics. A data lake stores larger volumes of diverse data, typically in flexible formats.
- Optional notebook (pp. 5–14). In Learner Lab use SageMaker/SageMaker AI → Notebooks → Notebook instances. The workshop uses `activity-nb`, `ml.t3.medium`, `LabRole`. Wait for **InService**, open Jupyter and create a `conda_python3` notebook called `create_line_graph`. Listing 1 installs Bokeh and writes `lines.html`. Listings 2–3 show inline and grouped fruit bar charts. Run a separate Jupyter terminal for the supplied `aws s3 cp` of `yellow_tripdata_2017-01.csv`. Listing 4 in `create_graph_from_csv` uses pandas, samples 50 rows and plots `passenger_count` vs `total_amount`. Check the working path, notebook kernel and render output. Stop and delete the notebook instance at the end.
- Wrap-up (pp. 15–20). Keep the original WordFreq application for Task D, include relevant screenshots, use the coursework account for assessment and check the brief’s submission requirements. [Slides](#week-11-slides--20-pages) · [Jupyter command handout](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 11/jupyter_cmds.txt>)

## Searchable source text

The extracts below support exact-term search across the supplied slides and labs. Use the source PDF for illustrations, screenshots, QR codes and visual layout. Slide text can contain typos, dated AWS descriptions and output from teaching accounts. Use the weekly summaries and assessment checklist above to interpret it. Use the command handouts for command syntax and read each command in context before using it in a lab.

- [Slides by PDF page](#slides-by-pdf-page)
- [HTML lab handouts](#html-lab-handouts)
- [Command handouts and script reference](#command-handouts-and-script-reference)
- [Asset inventory](#asset-inventory)

### Slides by PDF page

#### Week 0 slides — 4 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 0/Slides.pdf>)

**Week 0 · PDF page 1**

```text
Academy Demo
Course content, labs and grades
```

**Week 0 · PDF page 2**

```text
Main content
Ignore Discussions
(use BB instead)
View grades from
Knowledge Checks
CF Course Homepage
```

**Week 0 · PDF page 3**

```text
‘Modules’ is our main focus.
Complete ‘Introduction’ and
Module 1 during Week 1
(approx. 1 hour in total)
Ignore!
Use support methods
as described earlier
Course Modules
```

**Week 0 · PDF page 4**

```text
Videos are 2-20 minutes long
Student Guide is a PDF, often
with more detail than videos.
Ignore ’Activities’ in this Guide.
Labs are full exercises in the AWS
Console, 30-60 minutes long
Tests have 10 questions, can be
tricky, but can be re-attempted
(80% required to pass)
Typical Module Items
```

#### Week 1 slides — 33 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 1/Slides.pdf>)

**Week 1 · PDF page 1**

```text
Intro to LSDE
EMATM0051 –  Large Scale Data Engineering
Dr.JinZheng, Lecturer
Dr.Mohammad Golbabaee, Senior Lecturer
Dr.Sebastien Rochat, Senior Lecturer
Dr.Qiang Liu, Lecturer
```

**Week 1 · PDF page 2**

```text
LSDE Team
▪Lecturers: Dr Jin Zheng (jin.zheng@bristol.ac.uk),  Week 1
Dr Qiang Liu (qiang.liu@bristol.ac.uk),  Week 8, 9,11
Dr Sebastien Rochat  (s.rochat@bristol.ac.uk)  Week 5, 7, 10
Dr Mohammad Golbabaee
(m.golbabaee@bristol.ac.uk) Week 2, 3, 4
Image courtesey of https://pixabay.com
```

**Week 1 · PDF page 3**

```text
What is large-scale data engineering in
your mind (use three words)?
https://www.menti.com/al3ky8kgmbk8
```

**Week 1 · PDF page 4**

```text
What does LSDE cover?
Can you give me an example of
Cloud Computing  the cloud service you are
currently using?
https://www.menti.com/al3ky8kgmbk8
```

**Week 1 · PDF page 5**

```text
What does LSDE cover?
Big Data
```

**Week 1 · PDF page 6**

```text
Overview of the LSDE Unit
```

**Week 1 · PDF page 7**

```text
Housekeeping Overview 2026/27
▪Latest unit info on the BlackBoard LSDE page!
▪Unit content:
– Asynchronous (‘on-demand’) Material
– Synchronous (‘live’) Sessions –On Campus
▪Unit credits: 20 (approx. 200 hours study in TB1)
▪Assessment: 100% coursework
– 1 formative
– 1 summative submission
Image courtesey of https://pixabay.com
```

**Week 1 · PDF page 8**

```text
Asynchronous Material
▪ Available from Fridays (previous week)
▪ Links on LSDE BlackBoard website
▪ Weeks 1-5, 7
– AWS Academy Cloud Foundations Course
➢ Official course from AWS
➢ 10 video-based modules, 8 practical labs/activities
➢ On completion:
• Receive a digital badge of completion for your CV
• Optionally attempt the AWS Cloud Practitioner certification exam
▪ Weeks 8-11
– Google Cloud technologies & the Hadoop Ecosystem
– Spark & Stream Processing
– DevOps & Managing Big Data
```

**Week 1 · PDF page 9**

```text
Synchronous ‘Workshop’ Sessions
▪ Weekly ‘live’ meeting:
Groups  Time  Location
Group 1  Thursday 10:00-12:00  TQ SLOANE ROBINSON M.201
Group 2  Thursday 13:00-15:00  TQ SLOANE ROBINSON M.201
Group 3  Friday 11:00-13:00  TQ SLOANE ROBINSON M.201
Group 4  Friday 14:00-16:00  TQ SLOANE ROBINSON M.201
▪ Workshop Focus:
– This week’s async (on-demand) lectures or tasks
– Include worked examples and student requests via Feedback Form
Note: These details may change! Updates always on BB.
```

**Week 1 · PDF page 10**

```text
Assessments
▪ Assessment 1 (Formative)
–  Completion of all tests and labs/activities on the
AWS Cloud Foundations course in Weeks 1-7
▪ Assessment 2 (Summative – 100%)
–  Introduced around mid-term:
➢ Architect, implement and deploy cloud
infrastructure for an existing app
➢ Run tests to ensure security, scalability, etc.
➢ Submit a final project report with details of
each stage of the process
–  Submission (December)
Image courtesey of https://pixabay.com
```

**Week 1 · PDF page 11**

```text
Coursebooks
▪Main text to accompany Cloud Foundations course:
– Piper, Ben, and Clinton, David: “AWS Certified Cloud
Practitioner Study Guide”: CLF-C02 Exam, Sybex, 2023
➢ Available as an e-book from the University Library
▪Supplementary text (more technical):
– Wittig, Michael: “Amazon Web Services in Action”
Manning, 2018
➢ Available as an e-book / video from the University Library
▪See: Resource Lists on the LSDE BlackBoard Site
```

**Week 1 · PDF page 12**

```text
Further Unit Support
▪ Weekly Feedback Form
– Feedback Form by one day before your class(form in Blackboard>Unit Support>Support)
https://forms.office.com/Pages/ResponsePage.aspx?id=MH_ksn3NTkql2rGM8aQVG_k7Prl
8_D5LhX7-4IIAyTFUMzNPWEpXSkVKQkRMWjhQNFkxOERUTzhQUS4u
▪ Discussion Forums
– Blackboard unit website > Discussions
– Moderated by staff & TAs, but feel free to help others if you can!
▪ Office Hours (On Blackboard>Unit Support>Support)
– One-to-one online assistance from unit staff / TAs
– Booked as a 15-min session via Teams site
– General hours will be stated on BlackBoard, but may change from week to week
– Link
s/jsFjtHy9 https://outlook.office365.com/-kCyvuUwrzivcA2owa/calendar/ematlsdeofficehours@bristol.ac.uk/bookings/
Image courtesey of https://pixabay.com
```

**Week 1 · PDF page 13**

```text
Unit Tools Overview
BlackBoard site, Discussion Forums,
Weekly Feedback Form
```

**Week 1 · PDF page 14**

```text
AWS Academy
Cloud Foundations
```

**Week 1 · PDF page 15**

```text
AWS CF Course Pre-requisites
▪Broadband Internet Connection
▪Chrome or Firefox Web Browser
▪SSH Client (e.g. the free PuTTy client on Windows)
– OR admin permissions to install one
▪AWS Academy Account
– Sign-up invitation link sent to you by email.
– Sign-up issues: email Unit Director
```

**Week 1 · PDF page 16**

```text
AWS CF Course Module Recommendation
Week 01  Introduction to Unit
Module 1: Cloud Concepts Overview
Week 02  Module 9: Cloud Architecture
Module 3: AWS Global Infrastructure Overview
Week 03  Module 4: AWS Cloud Security  2 Labs
Module 5: Networking and Content Delivery
Week 04  Module 6: Compute  1 Lab, 2 Activities
Week 05  Module 7: Storage  2 Labs
Module 8: Databases
Week 06  READING WEEK
Week 07  Module 2: Cloud Economics and Billing  1 Lab
Module 10: Auto Scaling and Monitoring
```

**Week 1 · PDF page 17**

```text
AWS Academy
```

**Week 1 · PDF page 18**

```text
Activity
```

**Week 1 · PDF page 19**

```text
Discussions: Cloud computing deployment
models
– On-premises (Private Cloud): traditional company-owned data centre, e.g.
HPE
– Public Cloud: massively scalable compute resources using software-
defined infrastructure across multiple data centres. A commercial cloud
vendor, e.g., AWS, Azure, GCP
– Hybrid: combination of On-premises and Public Cloud offers advantages of
both. Extend and grow infrastructure into the cloud
```

**Week 1 · PDF page 20**

```text
Discussions
▪ Compare on-premise and public cloud
– List the advantages and
disadvantages of both models
– List one or two scenarios where to
apply on-premise or public cloud
service
https://padlet.com/uob/compare-on-
premise-and-public-cloud-
ct071vwtai0peyij
```

**Week 1 · PDF page 21**

```text
Discussions
▪Cloud computing enables you to
think of (and use) your
infrastructure as software. Discuss
why this might be an advantage.
https://padlet.com/uob/cloud-
computing-enables-you-to-think-of-
and-use-your-infrast-
t7fkmu67htke44ju
```

**Week 1 · PDF page 22**

Visual lookup: responsibility matrix for On-premises, IaaS, PaaS and SaaS. Layers: applications, data, runtime, middleware, operating system and physical hardware.

```text
*aaS Summary
```

**Week 1 · PDF page 23**

```text
Exercise
▪Pizza As A Service: A successful pizza experience requires e.g.:
– Electric/Gas, Oven, Cooking/Fire, Pizza, Beer, Friends, Conversation
▪Who provides these in the following scenarios – the vendor or you?
– Homemade
– Communal Kitchen
– Takeaway
– Party
▪What are the advantages & disadvantages of each scenario?
```

**Week 1 · PDF page 24**

```text
Pizza as a Service
```

**Week 1 · PDF page 25**

```text
Pizza as a Service
```

**Week 1 · PDF page 26**

```text
Pizza as a Service
```

**Week 1 · PDF page 27**

Visual lookup: Pizza as a Service comparison. Homemade, Communal Kitchen, Takeaway and Party models transfer different responsibilities to the provider.

```text
Pizza as a Service
```

**Week 1 · PDF page 28**

```text
Another Comparison: Car as a Service
```

**Week 1 · PDF page 29**

```text
Another Comparison: Car as a Service
```

**Week 1 · PDF page 30**

```text
Another Comparison: Car as a Service
```

**Week 1 · PDF page 31**

Visual lookup: Car as a Service comparison, from owning and operating the car to buying transport as a service.

```text
Another Comparison: Car as a Service
```

**Week 1 · PDF page 32**

```text
Cloud Platform Models
▪Quiz:
https://forms.office.com/e/LdJRd
9iGK0
```

**Week 1 · PDF page 33**

```text
Thank you!
```

#### Week 2 slides — 31 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 2/Slides.pdf>)

**Week 2 · PDF page 1**

```text
LSDE Workshop
Week 2
Mohammad Golbabaee
```

**Week 2 · PDF page 2**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
```

**Week 2 · PDF page 3**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
1.  Review AWS exam guide for the “AWS Certified Cloud
Practitioner” exam
•  The CLF1 format has retired, now is about CLF-C02
•  Check what topics are in the exam & their weights.
```

**Week 2 · PDF page 4**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
1.  Review AWS exam guide for the “AWS Certified Cloud
Practitioner” exam
•  The CLF1 format has retired, now is about CLF-C02
•  Check what topics are in the exam & their weights.
2.  As we complete the course ensure all the exam topics are covered.
```

**Week 2 · PDF page 5**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
1.  Review AWS exam guide for the “AWS Certified Cloud
Practitioner” exam
•  The CLF1 format has retired, now is about CLF-C02
•  Check what topics are in the exam & their weights.
2.  As we complete the course ensure all the exam topics are covered.
3.  AWS recommendation “6 months exposure to AWS services before
the exam.
```

**Week 2 · PDF page 6**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
1.  Review AWS exam guide for the “AWS Certified Cloud
Practitioner” exam
•  The CLF1 format has retired, now is about CLF-C02
•  Check what topics are in the exam & their weights.
2.  As we complete the course ensure all the exam topics are covered.
3.  AWS recommendation “6 months exposure to AWS before the exam.
4.  The exam is not about programming. A mcq exam:
•  Similar format to cloud academy quizzes.
•  Easy questions: memorizing service names, what each does or not.
•  Difficult questions: analyse a case-study, understand the
needs/limitations, then suggest the best suited AWS service.
•  mcq choices can be tricky (distractors/confusing wrong-choices)
•  Worst: some new AWS services that weren’t covered in the textbook ..
may appear in exam choices (don’t panic…you can still pass)
```

**Week 2 · PDF page 7**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification
exam?”
1.  Complete this unit → all modules of AWS Cloud Academy course
(videos, labs, quizzes)
2.  As we cover topics weekly, read relevant chapters of Ben Piper’s
textbook
•  Each chapter has ~20 mcq questions. Good exam resource.
•  Solve these, check solutions (end of the book), re-do parts you
didn’t understand.
•  The book has also computer exercises, adds to your AWS
experience, but not a hard requirement for the exam.
3.  Take 2-page exam notes for each module, as you go.
4.  Give 2/3 weeks to consolidate/revise items above.
5.  See if you can find mock exams (sample mcqs) from web/aws.
6.  Book the exam: online or in-person exam.
•  In-person can be in the city of Bath (very close).
```

**Week 2 · PDF page 8**

```text
Feedback from Week 1
“How should we prepare ourselves for the AWS Certification exam?”
Can the 100$ exam be be reduced? e.g., through a University discount code?
•  Maybe, ask Dr Jin Zheng (jin.zheng@bristol.ac.uk).
```

**Week 2 · PDF page 9**

```text
Review of Cloud Concepts (Module 3 & 9)
▪ What do I actually need to learn?
–  Module 3 – Global Infrastructure
➢  Key module: be comfortable with the meaning and context of the following terms:
•  Region, Availability Zone, Data Centre, Points of Presence / Edge Locations
•  Service Scope: Availability Zone, Region, Global
–  Module 9 – Cloud Architecture (Well-Architected Framework)
➢  Understand the WAF 6 pillars as high-level priorities for a good cloud architecture
•  Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimisation, sustainability
➢  Be familiar with the concept of the ‘Nines’ of Availability
```

**Week 2 · PDF page 10**

```text
Moving to cloud
When you move your on-premises data centre to AWS
Cloud:
▪  You give up on provisioning/maintaining Hardware
layers for many goods
▪  Your workloads (see examples below) run virtually on
some AWS hardware
–  The VPC network you implement within the AWS
cloud
–  Your EC2 Virtual Machines
–  Storage buckets
–  Databases…
But where is the actual physical layer i.e., Hardware?
Why do I need to care about this?
```

**Week 2 · PDF page 11**

```text
Regions
AWS Region: a physical geographical location where you
select to run all your services from. The actual hardware
will be there… (though later you may go multi-region, if
needed).
Why Regions?
▪  Why I should care where my services are running from?
▪  Or my where my data is stored?
▪  Why AWS has such global multi-region distribution?
https://aws.amazon.com/about-aws/global-infrastructure/?p=ngi&loc=1
```

**Week 2 · PDF page 12**

```text
Regions
AWS Region: a physical geographical location where you
select to run all your services from. The actual hardware
will be there… (though later you may go multi-region, if
needed).
Why Regions?
o  Low-latency service/content delivery to your users.
o  Meeting country-specific regulations/compliance
e.g., data compliance.
o  Service availability in a Region e.g., AWS Bracket
(quant-comp) isn’t physically built everywhere yet.
o  Service Costs may vary in different regions.
https://aws.amazon.com/about-aws/global-infrastructure/?p=ngi&loc=1
```

**Week 2 · PDF page 13**

```text
Regions
AWS Region: a physical geographical location where you
select to run all your services from. The actual hardware
will be there… (though later you may go multi-region, if
needed).
Resources in one Region are not automatically replicated to
other Regions. When you store data in a specific Region, it
is not replicated outside that Region. It is your
responsibility to replicate data across Regions, if needed.
Disaster recovery: regions are isolation from each other.
Fault tolerance against regional disaster.
Regions with restricted access e.g., China/US GoV.
https://aws.amazon.com/about-aws/global-infrastructure/?p=ngi&loc=1
```

**Week 2 · PDF page 14**

```text
Availability Zone (AZ)
Each Region has >=3 Availability Zones
•  Each AZ will have >=1 (typically 3) Data centres
•  Data centres: where the actual servers are.
Redundancy/parallel: Most AWS services, either by request or
automatically, can replicate/backup data in multiple AZs
•  Disaster-recovery/resilience
•  High availability
```

**Week 2 · PDF page 15**

```text
Availability Zone (AZ)
Each Region has >=3 Availability Zones
•  Each AZ will have >=1 (typically 3) Data centres
•  Data centres: where the actual servers are.
Redundancy/parallel: Most AWS services, either by request or
automatically, can replicate/backup data in multiple AZs
•  Disaster-recovery/resilience
•  High availability
Each AZ is physically separate from other AZs (but within 100km)
and has redundant power, networking, and connectivity.
•  Each AZ use different hardware/power resources than each
other AZ (adds to resilience).
•  AZs are interconnected with fast fibres → super-low latency
for multi-AZ deployment.
```

**Week 2 · PDF page 16**

```text
Availability Zone (AZ)
Each Region has >=3 Availability Zones
•  Each AZ will have >=1 (typically 3) Data centres
•  Data centres: where the actual servers are.
Redundancy/parallel: Most AWS services, either by request or
automatically, can replicate/backup data in multiple AZs
•  Disaster-recovery/resilience
•  High availability
The most fine-level you can choose/see is the AZ level.
•  Data centre locations aren’t disclosed, 24/7 high security
measures in place. Resilient against natural catastrophe. In
case of failure, automated processes move data traffic away
from the affected area.
```

**Week 2 · PDF page 17**

```text
Availability Zone (AZ)
Each Region has >=3 Availability Zones
•  Each AZ will have >=1 (typically 3) Data centres
•  Data centres: where the actual servers are.
Redundancy/parallel: Most AWS services, either by request or
automatically, can replicate/backup data in multiple AZs
•  Disaster-recovery/resilience
•  High availability
Often, the requested virtual compute, storage,…capacities will be
distributed over multiple physical servers (with low-latency, fast
interconnections).
•  Hypervisor a Virtual Machine (VM) administration software to
distribute VMs over physical machines.
```

**Week 2 · PDF page 18**

```text
Service Availability – the ‘Nines’
Definition. The portion of time the system
operates as normal.
100% - Down_times %
Note: since  service availability is the sum of all
components’ availability, an overall availability of
‘five 9s’ is extremely unlikely.
```

**Week 2 · PDF page 19**

```text
Service Availability – the ‘Nines’
Definition. The portion of time the system
operates as normal.
100% - Down_times %
Down times happen for many reasons
(high traffic, system faults etc)
Tolerance to down times can vary in
different applications
Multi-AZ deployment is one way to
ensure high availability.
•  When there’s a faulty node, switch
to another healthy node(s).  Note: since  service availability is the sum of all
components’ availability, an overall availability of
‘five 9s’ is extremely unlikely.
```

**Week 2 · PDF page 20**

```text
Point of presence/Edge location
AWS provides a global network of Points of
Presence locations
•  Enables faster (low-latency) content delivery
to users. Example: Get video data from
servers in India to US.
How does it work?
•  Cash the frequently-requested items in
Edge Locations
ELs are distributed globally
Used by AWS CloudFront service
•  A global Content Delivery Network (CDN), that
delivers content to end users with reduced
latency
```

**Week 2 · PDF page 21**

Visual only: “Now, It’s Your Turn” transition slide.

**Week 2 · PDF page 22**

```text
Activity
▪ Open your Cloud Academy Course webpage.
▪ From the bottom of the page launch the Sandbox Environment
▪ Follow instructions “Accessing AWS Management Console” to connect
to the AWS Management Console.
▪ From AWS Console, go to “Services” menu (top left) and one-by-one
select these services Amazon EC2, IAM, Lambda, and Route 53.
▪ Check which of the following services are global?
▪ Choose the EC2 link from the AWS “Services” menu, then click on
“Instances (running)”. Now you should be able to see one running
instance as below:
Please check the region and available zone that the instance belongs to.
Note: In Sandbox and standard labs, all service access is limited to the us-east-1 Region. If you load a
service console page in another AWS Region you will see access error messages.
```

**Week 2 · PDF page 23**

```text
Quiz
You would like to create a mirror image of your production environment
in another region for disaster recovery purposes. Which of the following
AWS resources do not need to be recreated in the second region?
A.IAM Roles
B.Amazon Route 53
C.EC2 Key Pairs
D.Lambda
https://jayendrapatil.com/aws-global-vs-regional-vs-az-resources/
```

**Week 2 · PDF page 24**

```text
Quiz
You would like to create a mirror image of your production environment
in another region for disaster recovery purposes. Which of the following
AWS resources do not need to be recreated in the second region?
(Hint: Which of those services are globally based?)
A.IAM Roles
B.Amazon Route 53
C.EC2 Key Pairs
D.Lambda
https://jayendrapatil.com/aws-global-vs-regional-vs-az-resources/
```

**Week 2 · PDF page 25**

```text
AWS Well-Architected Framework (WAF)
Describes key concepts, design principles, and
architectural best practices for designing and running
workloads in the cloud
•  WAF has 6 pillars
•  White papers (free PDFs) & practice Labs
(payable) available at here.
```

**Week 2 · PDF page 26**

```text
AWS Well-Architected Framework (WAF)
Reliability pillar
• How reliable is your service? How quickly you
recover from failure?
• Have you automated recovery (i.e. diagnose,
troubleshoot, and fix the fail) or is all still manual?
• Do you have Test recovery days? (simulations)
```

**Week 2 · PDF page 27**

```text
AWS Well-Architected Framework (WAF)
Performance efficiency
•  Right-size requested IT resources to meet evolving
business needs: Not too big (cost), Not too small (avoid
down times in peak/high-traffic times etc)
•  Go global: if needed, consider multi-regions deployment
(e.g. CloudFront) to reduce latency for global users.
•  Use serverless services e.g., AWS Lambda (minimal
service idle time, cheap, easy set up)
•  Democratize advanced techs: AWS offer loads of
advanced IT services e.g. AI/ML, NoSQL databases…
•  Don’t be afraid to explore these: may return a high
gain. Using these can be easy as just a few clicks,
rather than planning to hire new hardware/tech-
super-specialist.
```

**Week 2 · PDF page 28**

```text
AWS Well-Architected Framework (WAF)
Typical AWS cost drivers: compute, storage, outbound
data transfer.
Cost optimisation
→ Avoid unnecessary cost
•  Choose appropriate resources (not too big, not too
small) to meet the business need
•  Reserve capacity if you can to minimise cost.
•  Adopt a consumption model
•  Monitor where the money goes & Analysis your
monthly spendings.
Useful services to track your spending and see un-utilised
requested capacity:
•  AWS Billing Dashboard
•  Cost explorer
•  Cost & Usage report
```

**Week 2 · PDF page 29**

```text
AWS Well-Architected Framework (WAF)
Security
Protecting your accounts, users, systems, data…
•  Users have strong passwords? MFA?
•  Data encrypted? Systems Firewalls working?
•  Encryption for data at rest
•  Encryption for data on transit
•  Enable Traceability
•  AWS Cloud Trail service enables this: who
did what/when in your AWS account.
•  Test and be prepared for security events
Sustainability
Understand the environmental impact of your cloud
workloads e.g., their CO2 footprints: how much
computer power do you actually need? How much of
that is from renewable energy resources? Are there
more sustainable alternatives to use?
```

**Week 2 · PDF page 30**

```text
Your Optional Homework:
Global infrastructure of different vendors
▪Choose 4 vendors (GCP, AZURE,…)
▪Compare the global infrastructures of those vendors.
```

**Week 2 · PDF page 31**

```text
Week 3 Tasks
▪Cloud Foundations Course:
– Module 4 (Cloud Security) [includes Lab 1]
– Module 5 (Networking and Content Delivery) [includes Lab 2]
▪Support:
– Office Hours (on LSDE BB page)
– BB Discussion Forum
▪Optional: Feedback Form by 12pm on Friday
Thanx!
```

#### Week 3 slides — 24 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 3/Slides.pdf>)

**Week 3 · PDF page 1**

```text
DEaS/LSDE Workshop
Week 3
Dr Mohammad Golbabaee
```

**Week 3 · PDF page 2**

```text
Feedback from previous week
▪Lab Error: clicking on the AWS button results in error page:
“The credentials in your login link were invalid” (or similar)
•  Click logout link
•  Refresh lab page
•  Ensure your browser is
not in ‘incognito’ mode
and allows cookies &
JavaScript
•  Try again!
•  OR: restart lab,
try different browser
```

**Week 3 · PDF page 3**

```text
Feedback from previous week
▪do I need to remember all the AWS services (like EC2,  DynamoDB)
for the AWS Cloud Practitioner certification exam?
→Yep, those mentioned certainly.
```

**Week 3 · PDF page 4**

```text
Feedback from previous week
▪ Why do I get permission denied errors when attempted to
replicate video 3 of AWS course module 4 on setting up IAM?
→I suspect the issue isn’t related to examine IAM settings on Lab1, but rather replicating video’s steps
in Sandbox.
▪ NB: AWS Academy lab environment has many restrictions and not allowing to create IAM
user/role/policy is one of them. One exception is that in Lab1 students are allowed to create some
IAM users however that’s the only permission they have regarding to creating/modifying IAM
user/role/policy.
```

**Week 3 · PDF page 5**

```text
Review of Cloud Concepts (Modules 4 & 5)
▪ What do I actually need to learn?
– Module 4 – Cloud Security (IAM, …)
➢ Shared Responsibility Model – AWS’ responsibilities vs users’
➢ Essential IAM Components: Users, Groups, Roles, Policies – what do they do?
➢ Concepts: Authentication vs Authorisation, Data Encryption (at rest, in transit)
– Module 5 – Networking & Content Delivery (VPC, Route 53, CloudFront)
➢ Networking fundamentals (IP networks use subnets, routing, IP addresses)
➢ Essential VPC Components: VPC, Subnet, IGW, Route Table, Security Group, NAT
➢ Concepts: understanding of DNS and Content Delivery Networks (CDN)
```

**Week 3 · PDF page 6**

```text
Postal Addressing – Internet Inspiration
Information in postal address:
•  Coarse-level: Country, City
•  Fine-level: street name,
house number
researchgate.net
```

**Week 3 · PDF page 7**

```text
Computer Networking Fundamentals
▪Internet (IP) networks use IP addresses (street name + number)
commotionwireless.net
```

**Week 3 · PDF page 8**

```text
IP Addressing (v4)
▪ONLY @4 billion global unique
addresses!
▪Private networking ranges
introduced
▪These IP addresses are not
allowed to be used on the Internet,
only in private networks
▪This is fixed with IPv6 – allows
3.4 x 10^38 unique IP addresses!
```

**Week 3 · PDF page 9**

```text
Domain Name System (DNS)
▪‘Phone Directory’ – look up IP address for given web address
(domain name)
Requests  Checks with Route
www.example.com  53 for IP address
User  Returns IP address  DNS resolver  Returns IP address  Amazon Route
192.0.2.0  192.0.2.0  53
```

**Week 3 · PDF page 10**

```text
00001010.00000000. 00000000. 00000000
The fixed part  The flexible part you can chose
identifying your  from to identify your subnets or
entire private net  servers/ devices inside “VPC”
“VPC”  -- How many  ips?
CIDR block
Defines a range of IP addresses for your private
network or subnets
- to be used by IT resources inside
The number after “/” indicates how many binary
bits in the ip address (from left are) fixed
the rest (flexible part) is available for you to
allocate to your IT resources.
```

**Week 3 · PDF page 11**

```text
00001010.00000000. 00000000. 00000000
The fixed part  The flexible part you can chose
identifying your  from to identify your subnets or
entire private net  servers/ devices inside “VPC”
“VPC”  -- How many  ips?
Subnet “X”
00001010.00000000. 00000000. 00000000  CIDR block
Fixed par, identifier  Flexible part, give to  Defines a range of IP addresses for your private
of subnet “X”  your servers within  network or subnets
subnet “X”  - to be used by IT resources inside
-- How many ips?
The number after “/” indicates how many binary
bits in the ip address (from left are) fixed
the rest (flexible part) is available for you to
allocate to your IT resources.
```

**Week 3 · PDF page 12**

```text
00001010.00000000. 00000000. 00000000
The fixed part  The flexible part you can chose
identifying your  from to identify your subnets or
entire private net  servers/ devices inside “VPC”
“VPC”  -- How many  ips?
Subnet “X”
00001010.00000000. 00000000. 00000000  CIDR block
Fixed par, identifier  Flexible part, give to  Defines a range of IP addresses for your private
of subnet “X”  your servers within  network or subnets
subnet “X”  - to be used by IT resources inside
-- How many ips?
Subnet “Y”  The number after “/” indicates how many binary
bits in the ip address (from left are) fixed
00001010.00000000. 00000010. 00000000  the rest (flexible part) is available for you to
allocate to your IT resources.
Fixed par, identifier  Flexible part within
of subnet “Y”  subnet “Y”
-- How many?
```

**Week 3 · PDF page 13**

```text
Virtual Private Cloud (VPC)
▪  Enables defining your “private network” inside the AWS cloud
e.g., an organisation/company/department’s VPC
– gives networking options for network’s IT sub-components
(e.g., servers, databases)
– external access to other VPCs or wider internet
•  VPC belongs to only one region but can span multiple AZs.
```

**Week 3 · PDF page 14**

```text
Virtual Private Cloud (VPC)
▪  Enables defining your “private network” inside the AWS cloud
e.g., an organisation/company/department’s VPC
– gives networking options for network’s IT sub-components
(e.g., servers, databases)
– external access to other VPCs or wider internet
•  VPC belongs to only one region but can span multiple AZs.
•  A VPC is subdivided into >=1 Subnets
o  Each subnet is in one AZ and requires CIDR block that’s
a subset of CIDR of the mother VPC. CIDR blocks of
different subnets within a VPC cannot overlap!
Why subdividing to subnets?
```

**Week 3 · PDF page 15**

```text
Virtual Private Cloud (VPC)
▪  Enables defining your “private network” inside the AWS cloud e.g., an
organisation/company/department’s VPC
–  full networking options for private network’s sub-components
(e.g., servers, databases)
–  external access to other VPCs or wider internet
•  VPC belongs to only one region but can span multiple AZs.
•  A VPC is subdivided into >=1 Subnets
o  Each subnet is in one AZ and requires CIDR block that’s a
subset of CIDR of the mother VPC. CIDR blocks of different
subnets within a VPC cannot overlap!
Why subdividing to subnets?
enables to create boundaries around your private network’s sub-
components (e.g., servers, databases, IT resources)
o  Different departments using separate IT resources/workflows….
o  Multi-AZ (high availability): duplicating the network in one AZ
(subnet 1) to another AZ (subnet 2)).
o  Grouping IT resources within VPC based on their specific
access/security requirements.
```

**Week 3 · PDF page 16**

```text
VPC: public vs private subnets
Public vs private subnets  Depending on how IT subcomponents
should interface the public internet, e.g. a basic VPC can have 2
subnets:
▪ Public subnet gives two-way access to/from internet e.g.,
hosting a public website using EC2 instances
▪ private subnet gives one-way to internet (e.g., hosts a backend
database which access internet for update, but no outsider
should access the database).
```

**Week 3 · PDF page 17**

```text
VPC: connectivity & secure access
Create connectivity
▪  Internet Gateway (IGW): Connects
your VPC (i.e. public subnet) to the
internet (2-way traffic).
▪  NAT Gateway connects your private
subnet to internet (1-way traffic)
Route tables: pre-configured for local
traffic within VPC, but for internet traffic
“you” need to add IGW, NAT etc
```

**Week 3 · PDF page 18**

```text
VPC: connectivity & secure access
VPC security:
•  Network ACL (Access Control List) firewalls at subnet level.
•  Control traffic to/from a subnet
•  Default: allows all in/outbound traffic.
•  Security groups instance-level firewalls, to control terrific
to/from e.g., an EC2 instance.
•  Defaults: security groups deny all inbound traffic but
outbound to any IP is allowed.
•  You can modify both e.g., to allow inbound for users to
reach your webserver (an EC2 instance in a public
subnet).
o  Each instance must have least one security group attached.
```

**Week 3 · PDF page 19**

Visual only: “Now, It’s Your Turn” transition slide.

**Week 3 · PDF page 20**

```text
Activity: Design a VPC
Scenario: You have a small business with a website that is hosted on an Amazon
Elastic Compute Cloud (Amazon EC2) instance. You have customer data that is
stored on a backend database that you want to keep private. You want to use
Amazon VPC to set up a VPC that meets the following requirements:
▪ Your web server and database server must be in separate subnets.
▪ The first address of your network must be 10.0.0.0. Each subnet must have 256
total IPv4 addresses.
▪ Your customers must always be able to access your web server.
▪ Your database server must be able to access the internet to make patch updates.
▪ Your architecture must be highly available and use at least one custom firewall
layer.
21
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 3 · PDF page 21**

```text
Activity: Design a VPC
▪ Create the network Diagram
▪ Create the VPC in your Sandbox Lab
The instructions are in the following slides.
22
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 3 · PDF page 22**

Visual lookup: VPC Design Activity solution diagram. A regional VPC has public and private subnets in two AZs. The web tier sits in public subnets, the database tier in private subnets. The drawing identifies internet gateway, route tables, NAT gateway and security boundaries.

```text
Your architecture must be highly
available and use at least one custom
firewall layer.
```

**Week 3 · PDF page 23**

```text
Lab practical:
Create Your VPC
Unit BlackBoard > workshops > week 3 > open the
HTML file for this week3 lab practical
•  Follow the steps for the lab, starting with Start up
the Sandbox Lab and open the AWS Console
```

**Week 3 · PDF page 24**

```text
Week 4 Tasks
▪Cloud Foundations Course:
– Module 6 (Computing) [includes Lab 3 and two Activities / Labs]
```

#### Week 4 slides — 16 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Slides.pdf>)

**Week 4 · PDF page 1**

```text
DEaS/ LSDE Workshop
Week 4
Dr Mohammad Golbabaee
```

**Week 4 · PDF page 2**

```text
Feedback from Week 4
 Differences between IAM Group and AWS Organizations?
AWS Organizations : linking multiple AWS accounts
 Collaborating departments/external companies.
 Get bulk AWS reservation deals and share reserved resources with organisation members.
 Consolidated billing
AWS Organizations is an account management service that lets you consolidate multiple AWS
accounts into an organization that you create and centrally manage. With Organizations, you can
create member accounts and invite existing accounts to join your organization. You can organize
those accounts into groups and attach policy-based controls.
IAM Group: An IAM user group is  a collection of IAM users in an AWS account.
```

**Week 4 · PDF page 3**

```text
Feedback from Week 4
Last week’s VPC activity
Can you explain this diagram?
```

**Week 4 · PDF page 4**

```text
Feedback from Week 4
Any questions on VPC lab?
•  Please use this session to ask TAs
•  Also a Youtube demo to watch!
```

**Week 4 · PDF page 5**

```text
Next week
– My colleagues will continue the unit after the reading week/break
Thank you!
```

**Week 4 · PDF page 6**

```text
Computing Services
Overview
```

**Week 4 · PDF page 7**

```text
Review of Cloud Concepts (Module 6)
 What do I actually need to learn?
– Module 6 – Compute
  Basic differences between EC2 (Virtual Machines), ECS/EKS (Containers), Lambda
(Serverless), Elastic Beanstalk (PaaS)
  EC2 Fundamentals: Launching (EC2 wizard steps), EC2 lifecycle
  EC2 Sizing (familiarity with instance types/families e.g., M, T, C, G/P )
  EC2 Cost Optimisation: On-demand, reserved, spot instance, …
  Use of Security Groups as firewalls for EC2
  Use of Key Pairs for admin access to EC2 instances
  Confidence in launching EC2 instances and accessing via SSH / RDP clients
```

**Week 4 · PDF page 8**

Visual lookup: purchasing models table for On-Demand, Spot, Reserved and Dedicated Hosts.

```text
EC2 pricing models
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 4 · PDF page 9**

```text
Activity: Discuss with your neighbor
(EC2 pricing models)
Scenario 1: You are developing a machine learning model for your customer. This
task is not time-critical and can survive unexpected shutdowns. You also want this
service as cheap as possible. Which pricing models would you choose?
Scenario 2 : You have an online sales business, and your web application is running
24/7 over several years. Your application has steady requests on weekdays but
experiences spikes in demand at the weekend. Currently, you are thinking about
moving your web application to AWS EC2.  Which pricing models would you choose?
1- On-demand instances
2- Reserved instances
3- Spot instances
4- Dedicated host
10
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 4 · PDF page 10**

```text
Activity: Discuss with your neighbor
(EC2 life cycle)
Discuss the functionality and use-case of the following EC2 instance states
regarding the EC2 Lifecycle:
1.  Start instance
2.  Stop instance
3.  Terminate instance
4.  Reboot instance
11
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 4 · PDF page 11**

```text
Activity: Discuss with your neighbor
(EC2 AMI)
What’s Amazon Machine Image
(AMI)?
Difference between AMI options:
1. Quick Start
2. My AMIs
3. Amazon Marketplace AMI
4. Community AMIs
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 4 · PDF page 12**

```text
Lab practical:
Connecting to a
Linux Instance
Unit BB  > workshops > week 4 > open
the HTML file for this week4 lab practical
•  Follow the steps for the lab, starting
with Start up the Sandbox Lab and
open the AWS Console
```

**Week 4 · PDF page 13**

```text
Unit Mid  -term feedback
–Please take 5-10 mins time to complete
–Scan the QR code
Thank you!
```

**Week 4 · PDF page 14**

```text
Connecting to a
Windows Instance
Homework Activity
```

**Week 4 · PDF page 15**

```text
Connecting to a Windows Instance via RDP
Ensure you have a Remote Desktop (RDP) Client installed on your PC
– Windows PCs have a default ‘Remote Desktop’ client, Mac/Linux do not
Launch a Windows EC2 instance in a default or public subnet
– Ensure that you have the key pair file (.pem) available on your PC
– Ensure that the Security Group has the incoming RDP port (3389) open for you
Select the instance and click Connect in the EC2 Console
– Select RDP client tab, click Get password, browse to your .pem file
– Copy Public DNS, User name and Password to a new profile in the RDP client
and connect
https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/connecting_to_windows_instance.html
```

**Week 4 · PDF page 16**

```text
Week 5 Tasks
Cloud Foundations Course:
– Module 7 (Storage) [includes Lab 4]
– Module 8 (Databases) [includes Lab 5]
```

#### Week 5 slides — 31 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 5/Slides.pdf>)

**Week 5 · PDF page 1**

```text
LSDE Workshop
Week 5
Dr Sebastien Rochat
```

**Week 5 · PDF page 2**

```text
Mid-term unit evaluation
184 responses (46%  )
Likes/positive comments  Changes suggested
Teaching staff  More time for practical exercises
Workshops/practical labs  Other cloud systems than AWS
Teaching pace  Reduce overlap between
asynchronous and in-person
sessions
AWS Academy material
```

**Week 5 · PDF page 3**

```text
Review of Cloud Concepts (Modules 7, 8)
▪ What do I actually need to learn?
– Module 7 –  Storage
➢ Understand the differences between ‘object’ storage and ‘block’ or ‘file’ storage
➢ Differentiate between Amazon EBS, Amazon S3, Amazon EFS, and Amazon S3
Glacier
➢ In this session, you will get hands-on experience with S3 buckets,
uploading/downloading files, etc.
```

**Week 5 · PDF page 4**

Blank slide in the supplied PDF.

**Week 5 · PDF page 5**

```text
Storage in AWS
```

**Week 5 · PDF page 6**

```text
EBS: Elastic Block Store
▪ EBS volume is a network drive you can attach to your instances while they run
– A bit like a “network USB stick”!
▪ Allows to keep data even if instances are terminated
– Also, EBS snapshots can create backups of EBS at any point in time
▪ Mounted to one instance at a time; can be transferred between instances
quickly
▪ Bound to a specific AZ
– But snapshots can be moved across AZs
▪ Provisioned capacity (size in GBs, and IOPS)
▪ From a technical point of view
– Files are split into fixed size chunks of data →  blocks
– optimal for low-latency transactional operations, I/O-intensive workloads
```

**Week 5 · PDF page 7**

```text
S3: Simple Storage Service
▪ One of the main building blocks of AWS
– “infinitely scaling” storage with many price classes
– Files stored in buckets (flat structure)
– Good for unstructured and large data sets
▪ Used by many websites
▪ Used by many AWS services
▪ Use cases  Nasdaq stores 7 years of data
– Backup and storage, disaster recovery  in S3 Glacier
– Archival
– Hybrid on-premises/cloud storage
– Application or media hosting
– Data lakes and data analytics:
– Software delivery
– Static websites  Cisco runs analytics on its data
and gains business insights
```

**Week 5 · PDF page 8**

```text
EFS: Elastic File Storage
▪ Managed network file system
– Tree-like hierarchical organisation
– Can be mounted on 100s of EC2 instances
➢ ideal when files are shared and managed by multiple hosts
– Works only with Linux EC2 instances
– Is multi-AZ (EC2s from different AZs can connect to the same EFS volume)
– EFS Infrequent Access for files not accessed frequently
➢ Can be implemented with a lifecycle policy
```

**Week 5 · PDF page 9**

```text
Choosing the Right Storage Service in AWS
Scenario 1:
You're a developer and you plan to build out an application to transcode
large media files like videos. You will be using an AWS Lambda function to
perform the transcoding, but you need a place to store both the original
media files and the transcoded media files. Due to regulations, you need to
store these files for at least a year. Which of the storage services that we've
talked about in this course should you use?
Answer: Amazon S3.
```

**Week 5 · PDF page 10**

```text
Choosing the Right Storage Service in AWS
Scenario 1:
You're a developer and you plan to build out an application to transcode
large media files like videos. You will be using an AWS Lambda function to
perform the transcoding, but you need a place to store both the original
media files and the transcoded media files. Due to regulations, you need to
store these files for at least a year. Which of the storage services that we've
talked about in this course should you use?
Answer: Amazon S3.
```

**Week 5 · PDF page 11**

```text
Choosing the Right Storage Service in AWS
Scenario 2:
You're an architect for an ecommerce company that wants to run their
MySQL database on an EC2 instance. This database needs a storage layer to
store their order and customer information. The database will frequently be
accessed and updated, so the storage layer needs to respond quickly. It's
important that the storage is fast and durable. Which AWS storage service
should you use?
Answer: Amazon EBS.
```

**Week 5 · PDF page 12**

```text
Choosing the Right Storage Service in AWS
Scenario 2:
You're an architect for an ecommerce company that wants to run their
MySQL database on an EC2 instance. This database needs a storage layer to
store their order and customer information. The database will frequently be
accessed and updated, so the storage layer needs to respond quickly. It's
important that the storage is fast and durable. Which AWS storage service
should you use?
Answer: Amazon EBS.
```

**Week 5 · PDF page 13**

```text
Choosing the Right Storage Service in AWS
Scenario 3:
You're creating an application on multiple instances. By default, this
application stores user uploads on the local file system. Since you want to
use multiple instances, you will need to move this application installation
and all of the user customizations into a shared storage platform. Which
storage option would you use?
Answer: Amazon EFS.
```

**Week 5 · PDF page 14**

```text
Choosing the Right Storage Service in AWS
Scenario 3:
You're creating an application on multiple instances. By default, this
application stores user uploads on the local file system. Since you want to
use multiple instances, you will need to move this application installation
and all of the user customizations into a shared storage platform. Which
storage option would you use?
Answer: Amazon EFS.
```

**Week 5 · PDF page 15**

```text
Knowledge check
▪Check out the Role Play activity on Blackboard to check your
knowledge on storage options in AWS!
```

**Week 5 · PDF page 16**

```text
Review of Cloud Concepts (Modules 7, 8)
▪ What do I actually need to learn?
– Module 7 – Storage
➢ Understand the differences between ‘object’ storage and ‘block’ or ‘file’ storage
➢ Differentiate between Amazon EBS, Amazon S3, Amazon EFS, and Amazon S3
Glacier
➢ Get some hands-on experience with S3 buckets, uploading/downloading files, etc.
– Module 8 – Databases
➢ Understand some basic differences between ‘Relational’ (SQL) and ‘Non-
relational’ (NoSQL) databases
➢ Identify the benefits & drawbacks of using RDS vs managing a database yourself
➢ Get some hands-on experience with Amazon RDS tables, adding/removing Items,
etc.
```

**Week 5 · PDF page 17**

```text
Relations vs. Non-
relational databases
```

**Week 5 · PDF page 18**

```text
Databases intro
-  Storing data on disk (EFS, EBS, S3) has limitations
-  Sometimes it is necessary to structure the data into a database
-  Indexes can be built to efficiently query/search through the data
-  Relationships can be defined between datasets
-  Databases  are  optimised  for  a  purpose  and  come  with
different features, shapes and constraints
```

**Week 5 · PDF page 19**

```text
Relational databases
-  Look just like Excel spreadsheets, with links between them!
-  Can use SQL language to perform queries/lookups
Student ID  Dept ID  Name  Email  Student ID  Subject
1  M01  Joe Miller  joe@abc.com  1  Physics
2  B01  Sarah T  sarah@abc.com  1  Chemistry
1  Math
Dept ID  Dept Head  Email  Phone  2  History
M01  Kelly Jones  kelly@abc.com  +0123456789  2  Geography
B01  Satish Kumar  satish@abc.com  +1234567890  2  Economics
```

**Week 5 · PDF page 20**

```text
NoSQL Databases
-  NoSQL = non-SQL = non relational databases
-  NoSQL databases are purpose built for specific data models and
have flexible schemas for building modern applications
-  Benefits:
-  Flexibility, easy to evolve model
-  Scalability: designed to scale-out by using distributed servers
-  High-performance: optimised for a specific data model
-  Highly functional: types optimised for the data model
-  Examples:  key-value,  documents,  graphs,  in-memory,  search
databases
```

**Week 5 · PDF page 21**

```text
NoSQL data example: JSON
-  JSON = JavaScript Object Notation
-  JSON is a common format that fits  {
“name”: “John”,
into a NoSQL model  “age”: 30,
-  Data can be nested  “cars”: [
“Ford”,
-  Fields can change over time  “BMW”,
“Fiat”
],
“address”: {
“type”: “house”,
“number”: 23,
“street”: “Dream Road”
}
}
```

**Week 5 · PDF page 22**

```text
Relational versus non-relational databases
Relational (SQL)  Non-Relational
Data Storage  Rows and columns  Key-value, document, graph
Schemas  Fixed  Dynamic
Querying  Uses SQL  Focuses on collection of
documents
Scalability  Vertical  Horizontal
ISBN  Title  Author  Format  {
ISBN: 3111111223439,
Title: “Withering Depths”,
Example  3111111223439  Withering  Jackson,  Paperback  Author: ”Jackson, Mateo”,
Depths  Mateo  Format: “Paperback”
}
3122222223439  Wily Willy  Wang,  Ebook
Xiulan
23  AWS Slide
© 2019 Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 5 · PDF page 23**

Visual lookup: example representations of relational tables and DynamoDB, document stores and graphs.

```text
Relational versus non-relational databases
order  Dynamo DB
ID  ID  color
1  red
2  blue
Customer ID  address  …  …
address
```

**Week 5 · PDF page 24**

```text
What is Amazon DynamoDB?
Fast and flexible NoSQL database service for any scale
•  NoSQL database tables
•  Virtually unlimited storage
•  Items can have differing
attributes
Amazon DynamoDB  •  Low-latency queries
•  Scalable read/write throughput
25  AWS Slide
© 2019 Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 5 · PDF page 25**

```text
DynamoDB demo here
26
© 2019 Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 5 · PDF page 26**

```text
DynamoDB Eventual vs Strong Consistency
▪Horizontal scaling introduces delay in
propagation of updates – this is known
as eventual consistency
▪For item data reads, choose
– Eventual consistency reads (returning
possible stale data, but suitable for
aggregate data)
– Strong consistency reads (current data,
necessary for critical transactions), but
these have lower performance and cost
twice as much in read capacity units.
```

**Week 5 · PDF page 27**

```text
S3
Activity
```

**Week 5 · PDF page 28**

```text
Activity – S3 buckets (Host a static website)
• Create an S3 bucket (uniquely named, keep all
parameters as default)
• Download Bristol.txt from Blackboard
• Upload Bristol.txt to your S3 bucket
• Launch an EC2 instance with access permissions to the
bucket
• Use the command line to copy the file from the S3 bucket
to the EC2 instance
Follow the step-by-step instructions provided on Blackboard
```

**Week 5 · PDF page 29**

```text
RDS
Challenge Activity
```

**Week 5 · PDF page 30**

```text
Activity – using RDS
▪ Task introduction:
– In the AWS Academy course Sandbox, we will set up an EC2 instance with
SSH access, an S3 bucket and an RDS database
– We will then:
➢ obtain some CSV finance data and upload it to S3
➢ use the AWS CLI to copy the data from S3 to the EC2 instance
➢ use the AWS CLI to import the CSV data to RDB
➢ access and modify table data via the AWS Console and CLI.
Follow the step-by-step instructions
provided on Blackboard
```

**Week 5 · PDF page 31**

```text
Week 7 Tasks
▪Cloud Foundations Course:
– Module 2 (Cloud Economics & Billing)
– Module 10 (Auto Scaling & Monitoring) [includes Lab 6]
▪Support:
– Office Hours (form in Teams Site)
– BB Discussion Forum
▪Optional: Feedback Form by 12 pm on Wednesday
▪Sandbox: Experiment in the Cloud Foundations course Sandbox!
```

#### Week 7 slides — 27 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/Slides.pdf>)

**Week 7 · PDF page 1**

```text
LSDE Workshop
Week 7
Dr Sebastien Rochat
```

**Week 7 · PDF page 2**

```text
Congratulations on finishing the CF course!
▪Please now attempt the Course
Assessment on AWS Academy (this
is part of your formative assessment)
▪If successful, claim your free badge
– Click on ‘Claim your badge’ at the
bottom of the course page
– You have to do it before the end of
TB1 –  the badge can’t be claimed
after that!
▪Save the badge and use in your
LinkedIn profile / CV
```

**Week 7 · PDF page 3**

```text
Coursework
▪ Released this week!
▪ Go to Blackboard: Unit Assessment, Data Science cohort:
–  pdf file with all instructions (read it very  carefully!)
–  zip file for the practical part (lsde-wordfreq-app.zip)
➢  Read and follow the readme.txt file!
–  data.zip file contains files that you will use in the practical exercise
–  If you get stuck during the setup process, have a look at the video demos
▪ Questions?
–  FAQ menu on Blackboard
–  Blackboard forum, feedback form or Office hours (links on next slide)
–  Please don’t email individual lecturers
▪ Deadline: 8th  December, 1 pm UK time  (late submissions are penalised!)
–  Multiple submissions not  authorised
–  Submit to correct submission point for your cohort please!
```

**Week 7 · PDF page 4**

```text
Support available
▪15-minute online session in Teams with teaching team:
Book via Office Hours booking link on Blackboard
– Link to book office hours
– You will receive a calendar invitation
➢ Follow links in calendar to manage the booking (view / cancel)
▪Feedback form for any question you would like to see discussed at
next week’s session: LSDE Feedback Form
```

**Week 7 · PDF page 5**

```text
Learner Lab –  Weeks 7-11 and Coursework
▪ Unlike the CF labs or Sandbox, this is persistent (assets remain!)
▪ You have 2 accounts with $50  credit each.
– One account [194056]  can be used for workshops in weeks 7-11
– One account  [194057]  can be used for the coursework (requires < $50)
– When credit reaches $0, the account becomes INACCESSIBLE (by anyone)!!
▪ BEWARE: Assets like RDS clusters drain credit quickly!!
– Stop or delete all assets such as EC2 instances you no longer need
▪ New lab behaviour in LearnerLab:
– Knowledge check before accessing LearnerLab
– Each session lasts for 4 hours.
– Any stopped EC2 instances are restarted in the next session!
▪ Learner Labs are also limited in services/permissions
– See Learner Lab README file on Lab page
```

**Week 7 · PDF page 6**

Visual lookup: diagrams.net AWS architecture example with load balancer and EC2 placement.

```text
Tool
▪ https://app.diagrams.net/
▪ Click on File, then New Diagram,
▪ Open Cloud, then AWS, then click
on one of the icons
▪ Then you can draw an AWS
architecture (e.g., high available
web application using auto scaling
and elastic load balancing)
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 7**

```text
Review of Cloud Concepts (Modules 2, 10)
▪What do I actually need to learn?
– Module 2 – Cloud Economics & Billing
➢ Fundamentals of cost on cloud: Compute, Storage, Data Transfer
➢ Pricing: Consumption, ‘Reserved’ contracts, Tiered pricing [use more, less per GB]
➢ Total Cost of Ownership (TCO): direct and indirect costs of owning a service
```

**Week 7 · PDF page 8**

```text
Review of Cloud Concepts (Modules 2, 10)
▪ What do I actually need to learn?
– Module 2 – Cloud Economics & Billing
➢ Fundamentals of cost on cloud: Compute, Storage, Data Transfer
➢ Pricing: Consumption, ‘Reserved’ contracts, Tiered pricing [use more, less per GB]
➢ Total Cost of Ownership (TCO): direct and indirect costs of owning a service
– Module 10 – Auto Scaling and Monitoring
➢ EC2 Auto Scaling: multi-AZ; usually works with ELB & CW to provide scheduled or
dynamic scaling (launching and terminating instances automatically)
•  Goes hand in hand with availability
➢ ELB: Managed load balancer; multi  -AZ; balances EC2, Containers, Lambda functions
➢ CloudWatch: Metrics Collecting / Monitoring; offers Alarms; Dashboards; Custom Metrics
```

**Week 7 · PDF page 9**

```text
EC2 Auto Scaling &
Monitoring
Key concepts
```

**Week 7 · PDF page 10**

```text
Load balancing
Load balancers are servers that forward internet traffic to multiple servers (EC2) downstream
User 1  Load balancer
User 2
User 3
11
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 11**

```text
Why use a load balancer?
-  Spread load across multiple downstream instances
-  Expose a single point of access (DNS) to your application
-  Handle failure of downstream instances
-  Do regular health checks on instances
-  High availability across zones
Use cases
-  Call centres (increased throughout and availability)
-  Financial or insurance companies (scalability, reliability and security (firewalls))
-  AI-driven technology to track and analyse player and ball movement in sports (cost reduction)
-  Banking fraud detection (availability, scalability, low latency)
-  Fantasy sports platforms (peak demand, availability)
-  Education (coding lessons etc)
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 12**

```text
What’s an Auto Scaling Group?
-  In real life, the load on your websites and applications can change
-  This requires elasticity
-  In the cloud, you can create and get rid of servers very quickly
-  The goal of an auto scaling group (ASG) is to
-  Scale out (add EC2 instances) to match an increased load
-  Scale in (remove EC2 instances) to match a decreased load
-  Ensure we have a minimum and a maximum number of machines running
-  Automatically register new instances to a load balancer
-  Replace unhealthy instances
-  Cost saving: only run at an optimal capacity (principle of the Cloud)
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 13**

```text
Auto Scaling Group in AWS
Maximum size
Actual size / Desired capacity
Minimum size  Scale out as needed
EC2  EC2  EC2  EC2  EC2  EC2
instance  instance  instance  instance  instance  instance
AUTO SCALING GROUP
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 14**

```text
Auto Scaling Group with Load Balancer
Web Traffic
Load Balancer
EC2  EC2  EC2  EC2  EC2  EC2
instance  instance  instance  instance  instance  instance
AUTO SCALING GROUP
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 15**

```text
Auto Scaling Groups – Scaling Strategies
▪ Manual scaling: Update the size of an ASG manually based on own scripts or business logic
▪ Dynamic scaling: Respond to changing demand
–  Simple / Step scaling
➢ When a CloudWatch alarm is triggered (example CPU > 70%), then add 2 units
➢ When a CloudWatch alarm is triggered (example CPU < 30%), then remove 1
–  Target tracking scaling
➢ Example: I want the average ASG CPU to stay at around 40%
–  Scheduled Scaling
➢ Anticipate a scaling based on known usage patterns
➢ Example: increase the min. capacity to 10 at 5 pm on Fridays
▪ Predictive Scaling: Uses machine learning to predict future traffic ahead of time
–  Automatically provisions the right number of EC2 instances in advance
–  Useful when your load has predictable patterns
16
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 16**

```text
EC2 Auto Scaling Policy Types
No scheduled scaling  Dynamic or predictive
Provision sufficient resources to  For general scaling. Predictive
mitigate largest workload.  easier to use (as there is no
need to manually adjust rules)
but needs time to “settle”.
17
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 17**

```text
Scaling Behaviour Comparison
Simple scaling  Step scaling  Target tracking  Predictive
scaling
Mode  Reactive  Reactive  Reactive  Proactive
Requires  Yes  Yes  No  No
predefined
thresholds
Becomes more  No  Possible  Yes  Yes
aggressive
during steep
rise
18
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 18**

Course reference: the slide’s claim about the default termination policy is outdated. See Task B and the linked AWS documentation above.

```text
EC2 Auto-Scaling Termination Policies
▪ By default: ClosestToNextInstanceHour
–  Save money by terminating the instance you’re about to pay more for
▪ OldestLaunchTemplate/Configuration
–  Useful for deploying a new updated version of your application
▪ NewestInstance/OldestInstance
–  Terminate the most recently launched, or earliest launched, instance
19https://docs.aws.amazon.com/autoscaling/ec2/userguide/
ec2-auto-scaling-termination-policies.html
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 19**

```text
Amazon CloudWatch Metrics
▪CloudWatch provides metrics for every service in AWS
▪Metric is a variable to monitor (CPUUtilization, NetworkIn,…)
▪Metrics have timestamps
▪Can create a CloudWatch dashboard of metrics
– EC2 instances: CPU Utilisation, Status Checks, Network
➢ Default metrics every 5 minutes
➢ Options for detailed monitoring ($$$): metrics every 1 minute
– EBS volumes: Disk read/writes
– S3 buckets: BucketSizeBytes, NumberOfObjects, AllRequests
– Billing: Total estimated charge
– API calls
– Custom metrics
```

**Week 7 · PDF page 20**

```text
Amazon CloudWatch Alarms
▪Alarms are used to trigger notifications for any metric
▪Alarm actions
– Auto Scaling: increase or decrease EC2 instances “desired” count
– EC2 actions: stop, terminate, reboot or recover an EC2 instance
– SNS notifications: send a  notification to an SNS topic
▪Various options (sampling, %, max, min,…)
▪Can chose the period on which to evaluate the alarm
▪Example: create a billing alarm on the CloudWatch Billing metric
▪Alarm states: OK, INSUFFICIENT_DATA, ALARM
```

**Week 7 · PDF page 21**

```text
Alarm Components
Metrics may be based on
-  CPU use
-  Memory use
-  Database connections
-  …
Time periods can be seconds, minutes,
hours…
You can decide how many points over
or under the threshold will trigger the
alarm (here: 3)
OK  OK  OK  OK  AL  OK  OK  OK  OK  OK
23
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 22**

```text
Scaling Cooldowns
▪ A scaling cooldown helps you prevent your
Auto Scaling group from launching or
terminating additional instances before the
effects of previous activities are visible.
▪ Avoids concept of “thrashing”
–  Continually adding/removing instances
–  Thrashing may result in high bills!
25  https://docs.aws.amazon.com/autoscaling/ec2/userguid
e/Cooldown.html
© 2019, Amazon Web Services, Inc. or its Affiliates. All rights reserved.
```

**Week 7 · PDF page 23**

```text
Elastic Load Balancer
Activity – Use Sandbox (NOT LearnerLab)
```

**Week 7 · PDF page 24**

```text
Activity – Elastic Load Balancer
•  Create two EC2 instances
•  Each one with a small script to return a different message when connected
to via http.
•  Create a load balancer and register your instances with it
•  Observe the traffic being directed by the load balancer
•  Observe the effect of instance failure on your system
Follow the step-by-step instructions provided on Blackboard
```

**Week 7 · PDF page 25**

```text
Auto Scaling and
Monitoring
Activity – Use LearnerLab
```

**Week 7 · PDF page 26**

```text
Activity – Auto Scaling and Monitoring
•  Use the Learner Lab environment
•  Create an EC2 instance
•  Use your ECs instance as a template for an auto scaling group
•  Create an Auto Scaling Group with scaling policies
•  Create Cloud Watch alarms
•  Run a test by using a script saved in a S3 bucket
•  Observe the response of your ASG to the alarms
•  When you are finished, don’t forget to terminate all your resources (save $!)
Follow the step-by-step instructions provided on Blackboard
```

**Week 7 · PDF page 27**

```text
Week 8 Tasks
▪Google & MapReduce/Hadoop
– Watch videos (activity in workshops next week)
▪Support:
– Office Hours (form Blackboard)
– BB Discussion Forum
– Feedback Form
```

#### Week 8 slides — 39 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 8/Slides.pdf>)

**Week 8 · PDF page 1**

```text
LSDE Workshop
Week 8
Qiang Liu
```

**Week 8 · PDF page 2**

```text
Coursework deadline
8th December 2026, 13pm
```

**Week 8 · PDF page 3**

```text
Feedback from Week 8 – part 1
▪Coursework
– Questions: Discussion forum on BB and office hour, no email or Teams
– No questions leading to solutions or debugging
– No resubmission
– No email submission, e.g., AWS username & password
– Detailed format, word limit, document name, reference on BB
– Use Learner Lab [194057] for tutorials, [194056] for your coursework
```

**Week 8 · PDF page 4**

```text
Learner Lab – for CW + Weeks 8-11
▪Unlike the CF labs or Sandbox, this is persistent (assets remain!)
▪You have $50 credit per learner lab. The coursework requires < $50
– When credit reaches $0, the account is NOT ACCESSIBLE (by anyone)!!
▪BEWARE!! Assets like RDS clusters drain credit quickly!!
– Stop or delete all assets such as EC2 instances you no longer need
▪New lab behaviour:
– Each session lasts for 4 hours.
– Any stopped EC2 instances are restarted in the next session!
▪Learner Labs are also limited in services/permissions
– See Learner Lab README file on Lab page
```

**Week 8 · PDF page 5**

```text
The  WordFreq  Application
■Counts  words  intext files
■Outputs  the top  10 most
common  words
■Programmed  in GO
–Artificial10-20s  delay added
–Do  not modify  the code!
```

**Week 8 · PDF page 6**

```text
Feedback from Week 8 – part 2
▪can you explain more about worker node or shard
– Worker node: a component of a Hadoop cluster that is responsible for
storing and processing data.
– Shard: a smaller, manageable piece of a larger dataset. Horizontal
partitioning - rows  of a database table are held separately rather than being
split into columns  (vertical partitioning). A database shard can be placed on
separate hardware, and multiple shards can be placed on multiple
machines.
```

**Week 8 · PDF page 7**

```text
Review of Cloud Concepts (MapReduce)
▪ What do I actually need to learn?
– Google MapReduce / Apache Hadoop distributed processor
➢ Benefits:
• Splits complicated text-based processing between multiple cheap worker nodes
• Performance is much higher than for single powerful processing nodes
• Highly reliable due to multiple copies of data replicated across all worker nodes (hdfs)
• Map & Reduce functions are generally small and simple to write
➢ Drawbacks:
• Large processing tasks will need hundreds of nodes, so cost can increase
• All data is stored to disk during processing, which affects performance
• MR/Hadoop is becoming outdated
o Tools such as Apache Spark are far more speedy and flexible in languages supported
• MR/Hadoop is also a batch processor
o It doesn’t natively support real-time data processing
```

**Week 8 · PDF page 8**

```text
Office Hours this week
▪15-minute online session in Teams
▪Book via Office Hours booking form in Teams site
– If available dates are not shown, view page in browser:
https://outlook.office365.com/owa/calendar/ematlsdeofficehours@bristol.ac.u
k/bookings/s/jsFjtHy9  -kCyvuUwrzivcA2
– You will receive a calendar invitation
➢ Follow links in calendar to manage the booking (view / cancel)
```

**Week 8 · PDF page 9**

```text
Apache Hadoop
Activity
```

**Week 8 · PDF page 10**

```text
Overview - WordCount
1. Start a Hadoop cluster on AWS EMR
2. Download data files (books in text format)
3. Write mapper and reduce functions to count word frequency
4. Distribute data on HDFS
5. Run MapReduce on distributed data
6. Terminate your cluster when finished!
NOTE: copy commands from the hadoop-cmds.txt file, not this PDF!
```

**Week 8 · PDF page 11**

```text
Overview - WordCount
Please use the Leaner Lab [194057] for this activity.
Remember to terminate your cluster after the activity!
```

**Week 8 · PDF page 12**

Visual lookup: WordCount stages are input, map, shuffle and sort, reduce, and output.

```text
WordCount example using MapReduce
https://admicloud.github.io/www/_images/wordcount.png
```

**Week 8 · PDF page 13**

```text
What is AWS EMR?
▪ Managed ‘Big Data Platform’:
– Rapidly process, analyse or apply ML to Big Data using open-source
frameworks (Apache Hadoop, Spark, Hive, Presto, etc.)
– ‘EMR’ originally means ‘Elastic Map Reduce’, but Map Reduce/Hadoop is
no longer the most popular processor
– EMR provisions and manages a ‘cluster’ of EC2 instances
➢ You define the software configuration, e.g. Hadoop
➢ EMR manages scaling, HA, logs, adds features such as Jupyter Notebooks & IDEs
➢ Integration with EC2 Spot instances, S3, DynamoDB and other Big Data services
▪ EMR clusters continually use credits until you terminate them!
```

**Week 8 · PDF page 14**

```text
Launching a Hadoop Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS
management console
▪ Find the EMR service
▪ Click Create Cluster:  <- Use of other version may cause
– Name your cluster (e.g. hadoop)  security problem when logging in
– Amazon EMR release: emr-7.11.0
– Instance type: m4.large
– Set your EC2 keypair (or create one)
– Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 8 · PDF page 15**

```text
Launching a Hadoop Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS
management console
▪ Find the EMR service
▪ Click Create Cluster:
– Name your cluster (e.g. hadoop)
– Amazon EMR release: emr-7.11.0
– Instance type: m4.large
– Set your EC2 keypair (or create one)
– Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 8 · PDF page 16**

```text
Launching a Hadoop Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS
management console
▪ Find the EMR service
▪ Click Create Cluster:
– Name your cluster (e.g. hadoop)
– Amazon EMR release: emr-7.11.0
– Instance type: m4.large
– Set your EC2 keypair (or create one)
– Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 8 · PDF page 17**

```text
Launching a Hadoop Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS
management console
▪ Find the EMR service
▪ Click Create Cluster:
– Name your cluster (e.g. hadoop)
– Amazon EMR release: emr-7.11.0
– Instance type: m4.large
– Set your EC2 keypair (or create one)
– Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 8 · PDF page 18**

```text
Launching a Hadoop Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS
management console
▪ Find the EMR service
▪ Click Create Cluster:
– Name your cluster (e.g. hadoop)
– Amazon EMR release: emr-7.11.0
– Instance type: m4.large
– Set your EC2 keypair (or create one)
– Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 8 · PDF page 19**

```text
Add SSH access to Master Node
▪On cluster page (Summary), go to Network and security for
master node
```

**Week 8 · PDF page 20**

```text
Add SSH access to Master Node
▪ Add rule allowing SSH traffic from ‘My IP’ in ‘Source’
–If your IP changes due to different WiFi network, this must be updated
```

**Week 8 · PDF page 21**

```text
Add SSH access to Master Node
▪ Add rule allowing SSH traffic from ‘My IP’ in ‘Source’
–If your IP changes due to different WiFi network, this must be updated
```

**Week 8 · PDF page 22**

```text
SSH into master node
Use the Master public DNS address – note the hadoop username
ssh -i path/to/your/privatekey.pem  hadoop@master-public-dns
If you do not have SSH, use PuTTY (instructions in Week 5)
You may need to change the permission of your key
chmod 400 mykey.pem
```

**Week 8 · PDF page 23**

```text
From here
▪copy commands from the hadoop-cmds.txt file, not this PDF!
```

**Week 8 · PDF page 24**

```text
Set up data download script
▪ In your SSH session, create directory called books-input
mkdir  books-input
cd books-input
▪ Create bash script for downloading books – save it as
download_books.sh
#!/bin/bash
for i in {1000..1400}
do
wget " http://www.gutenberg.org/files/  $i/$i.txt"
done
```

**Week 8 · PDF page 25**

```text
Download a few books in text format
▪ Make script file executable
chmod +x download_books.sh
▪ Run it; this will download some open source books.
./download_books.sh
▪ Check that the books are downloaded, or check the
total size of the folder of downloaded books
cd ..
ls -lh books-input
du -sh books-input
```

**Week 8 · PDF page 26**

```text
Now we write the mapper…
▪ The mapper will read every line of every book, split them into
words, and output tuples (word, 1) for each word.
▪ The second element of these tuples (the 1) is really not that
necessary yet, but the general idea of the Map step is to
output a series of key-value pairs.
▪ These pairs are then sorted (or shuffled in Hadoop
terminology) so that all the values pertaining to a given key
end up in the same node before the Reduce step.
```

**Week 8 · PDF page 27**

```text
Write the mapper
▪ Still in the home directory, create a file called mapper.py:
#!/usr/bin/env python3
import sys
import string
for line in sys.stdin:
line = line.strip()
words =  line.split  ()
for w in words:
table =  w.maketrans  ('', '',  string.punctuation  )
w = w.translate  (table).lower()
print(w, '  \t', 1)
• Then make it executable
chmod  +x mapper.py
```

**Week 8 · PDF page 28**

```text
Test the mapper
▪ You can test your mapper by running something like this…
printf 'I love Hadoop\n Do you love Hadoop?' | ./mapper.py
```

**Week 8 · PDF page 29**

```text
Now we write the reducer…
▪ The reducer takes multiple outputs of the mapper function and
combines them. Create a file called reducer.py:
#!/usr/bin/env python3
from collections import defaultdict
import sys
word_count  = defaultdict  (int)
for line in  sys.stdin :
try:
line =  line.strip ()
word_then_count  = line.split  ()
word_count  [word_then_count  [0]] += int( word_then_count  [1])
except:
continue
for word, count in  word_count.items  ():
print(word, count)
```

**Week 8 · PDF page 30**

```text
Test the reducer
▪ First make it executable
chmod  +x reducer.py
▪ Test the reducer by sending the output of the mapper to it:
printf  'I love Hadoop\n Do you love Hadoop?' | ./mapper.py | ./reducer.py
```

**Week 8 · PDF page 31**

```text
Put the data on Hadoop Distributed File
System ( HDFS )
▪HDFS is a distributed file system that handles large data sets
running on commodity hardware.
▪It is used to scale a single Hadoop cluster to hundreds (and even
thousands) of nodes while ensuring high data storage reliability
▪Put your downloaded books onto HDFS with these commands
hdfs dfs -mkdir books-input
hdfs dfs -put books-input/**.txt books-input
```

**Week 8 · PDF page 32**

```text
Find Hadoop streaming jar file
▪We need to use the Hadoop streaming extension to run python files
on Hadoop, so we must locate the required java streaming jar file:
find /usr/lib/ -name *hadoop*streaming*.jar
▪If you got permission denied, try
Sudo find /usr/lib/ -name *hadoop*streaming*.jar
▪Copy one of the returned paths (any will do)
```

**Week 8 · PDF page 33**

```text
Run MapReduce on distributed data
▪Run the below command to run MapReduce wordcount on
distributed book data
hadoop  jar /usr/lib/hadoop/hadoop-streaming.jar -files
mapper.py,reducer.py  -mapper mapper.py -reducer reducer.py -input
books-input -output books-output
▪If this returns an error, try deleting then recreating HDFS books-
input folder. Then run above command again.
hdfs  dfs -rm -R books-input
hdfs  dfs -mkdir  books-input
hdfs  dfs -put books-input/**.txt books-input
```

**Week 8 · PDF page 34**

```text
Inspecting Output
▪The output should now be located in HDFS
directory books-output. You can copy it back
onto the master node with:
hdfs dfs -get books-output
▪This will put the books-output directory in your
master node’s home directory with some part-
0000x files, which you can then open and
inspect (e.g with less or nano).
▪ You should see a list of distinct words, along
with the count for that word across all the
books…
```

**Week 8 · PDF page 35**

Visual lookup: terminal preview of Hadoop part-file word counts.

```text
Inspecting Output…
```

**Week 8 · PDF page 36**

```text
Consolidating output
▪We get the same number of output files as reducers that were
running for our job
▪If we want a single merged output file, we can use HDFS to create
this – the output is always to our local filesystem (on the master):
hdfs  dfs -getmerge  books-output/part-* ~/books-output.txt
▪NOTE: the merged output is not ordered, just concatenated!
To fully order it would require a further map reduce job run with one
reducer…
```

**Week 8 · PDF page 37**

```text
Hadoop Activity Challenge [optional]
▪S3 can be used for EMR input/output instead of HDFS
– This is important for persistence of data after the cluster is terminated
– S3 objects are accessed using: s3://bucketname/keyname
▪If you have time:
– Copy the books-input directory to a new S3 bucket
[see https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html]
– Delete all HDFS data using commands given earlier
– Run the hadoop command again using S3 input/output directory references
– Check books-output files appear in your S3 bucket
– Does the processing speed with S3 seem faster or slower than with HDFS?
```

**Week 8 · PDF page 38**

```text
Remember to terminate your cluster!
```

**Week 8 · PDF page 39**

```text
Week 9 Tasks
▪Coursework:
– Ensure you have access to Learner Lab [194056] and can run through
setup
▪Apache Spark
– Watch videos (activity in workshops next week)
▪Support:
– Office Hours
– BB Discussion Forum
▪Optional: Feedback Form by Wednesday
```

#### Week 9 slides — 35 pages

[Original slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 9/slides.pdf>)

**Week 9 · PDF page 1**

```text
LSDE Workshop
Week 9
Dr Qiang Liu
```

**Week 9 · PDF page 2**

```text
Coursework
▪100% summative assessment
▪Part 1: The solution of Part 1 should basically be focused on what
you have learnt from AWS Academy Course. Please introduce the
services that are used to achieve the specified requirements of the
application in Part 1.
▪Part 2: All the solutions should basically be focused on what you‘ve
learnt from this class. It’s fine that you can mention very few
services in the AWS  for task D that we haven't covered however
that shouldn't be the main focus. All the services we have learnt
should cover the coursework.
```

**Week 9 · PDF page 3**

```text
AWS Account
```

**Week 9 · PDF page 4**

```text
Review of Cloud Concepts (Queues & Spark)
▪ What do I actually need to learn?
–  Queues
➢  Critical components in distributed applications
(i.e. in apps using multiple server components)
➢  Asynchronous, so support ‘retry’ functionality
➢  Act as a ‘buffer’, separating/decoupling system
components, so adding reliability to the architecture
–  Spark:
➢  All data is stored in memory (if possible) during processing, increasing performance
➢  Compatible with / an extension of the Hadoop ecosystem (e.g. uses HDFS)
➢  Each process step stored as RDD (resilient distributed dataset) so very robust and reliable
➢  Supports multiple programming languages including SQL
➢  Spark natively supports both batch and real-time data processing
Image: medium.com
```

**Week 9 · PDF page 5**

```text
SQS and SNS
Activity
Please use the Leaner Lab [194057] for this activity.
Remember to terminate your cluster after the activity!
```

**Week 9 · PDF page 6**

Visual lookup: SNS fan-out diagram. A producer publishes to a topic, and subscriptions forward messages to queues read by consumers.

```text
SQS and SNS
https://medium.com/awesome-cloud/aws-difference-between-sqs-and-sns-61a397bf76c5
```

**Week 9 · PDF page 7**

```text
Create the SQS Queue
▪ Create an SQS queue with the following non-default settings:
- Queue type: Standard
- Queue name: WorkQueue1
- Access policy: Advanced
- Replace the JSON policy code section that looks like this...:
"Principal": {
"AWS": "<12 digits>”
},
owner): by the following (this allows any AWS entity to write to the queue, not just the queue
"Principal": {
"AWS": "*"
},
```

**Week 9 · PDF page 8**

```text
Create the Amazon SNS Topic (1/2)
▪ Create a topic with the following non-default settings:
- Type: Standard
- Name: WorkNotification
-Access Policy: Basic, Everyone can publish, Everyone can
subscribe
- Click “Create topic”
```

**Week 9 · PDF page 9**

```text
Create the Amazon SNS Topic (2/2)
▪ Create a subscription for WorkQueue1:
-Topic: select WorkNotification
-Protocol: Amazon SQS
-Endpoint: select WorkQueue1
-Tick enable raw message delivery
-Click Create subscription
```

**Week 9 · PDF page 10**

```text
Create an S3 Bucket (1/2)
▪ Create a S3 bucket with a unique name
▪ Click on your S3 Bucket > Properties.
▪ Scroll down to 'Event notifications’,
click 'Create event notification'.
```

**Week 9 · PDF page 11**

```text
Create an S3 Bucket (2/2)
▪ Configure the following non-default settings:
- Event name: worker-ev
- Event types: [Select 'All object create events’]
- Destination: SNS topic
- SNS topic: [Select ‘  WorkNotification  ’]
▪ Return to the SQS Console page and you are expected to see 1 (test) message available
in each queue. Click “Poll for messages” to view the message
▪ Select WorkQueue1 and click Actions -> Purge.
```

**Week 9 · PDF page 12**

```text
Observe S3, SNS and SQS working together
▪Upload a file (any .txt file would be fine) to your S3 bucket
▪Return to the SQS Console page and you are expected to see 1
message available in the Queue.
– This means that the addition of a file to S3 was notified to your SNS topic, to
which the queue (SQS) is subscribed!
– Think: what would you need to change in order to be notified when a file is
deleted from the S3 bucket?
```

**Week 9 · PDF page 13**

```text
Finally –  Clear up your workspace
▪Delete your SNS Topic
▪Delete your Queue
▪Delete your S3 bucket (you will need to empty your bucket first)
```

**Week 9 · PDF page 14**

```text
Apache Spark
Activity
Please use the Leaner Lab [194057] for this activity.
Remember to terminate your cluster after the activity!
```

**Week 9 · PDF page 15**

```text
Summary –  Airline Data Analysis (details in following
slides)
1.  Start a Spark cluster on AWS EMR
2.  Access the master node via SSH and start the pyspark  shell
3.  Load the airline data into a spark dataframe(rdd) and view the schema
4.  Define a transformation for departure delays grouped by year
5.  View the transformation results and save in CSV format
6.  Terminate your cluster when finished!
NOTE: copy commands from the spark-cmds.txtfile, not this PDF!
```

**Week 9 · PDF page 16**

```text
Airline Data: 22 Years’ Arrivals & Departures
•  You should create a S3 bucket and upload airline.csv  to your bucket
before the class. Please note that this is a sample (~6GB) of the original
data.
•  You can find airline.csv on BB.
•  Uploading the file to S3 will take a long time, start with this before
launching the Spark cluster!
Data from: https://www.kaggle.com/datasets/bulter22/airline-data?resource=download
```

**Week 9 · PDF page 17**

```text
Airline Data: 22 Years’ Arrivals & Departures
•  121 million records from 1987 to 2008
Data from: https://www.kaggle.com/datasets/bulter22/airline-data?resource=download
```

**Week 9 · PDF page 18**

```text
Launching a Spark Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS management
console
▪ Find the EMR service
▪ Click Create Cluster:
–  Name your cluster (e.g. spark)
–  Select Spark in the Applications list
–  Primary instance type: m4.large
–  Core instance type: m4.large
–  Remove Task 1 instance group
–  Under cluster scaling: set Core instance size to 2
–  Set Cluster termination as shown
–  Untick “Publish cluster-specific logs to S3” under
Cluster logs
–  Set your EC2 keypair (or create one)
–  Set default IAM roles for EMR service and EC2
profiles
–  Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 9 · PDF page 19**

```text
Launching a Spark Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS management
console
▪ Find the EMR service
▪ Click Create Cluster:
–  Name your cluster (e.g. spark)
–  Select Spark in the Applications list
–  Primary instance type: m4.large
–  Core instance type: m4.large
–  Remove Task 1 instance group
–  Under cluster scaling: set Core instance size to 2
–  Set Cluster termination as shown
–  Untick “Publish cluster-specific logs to S3” under
Cluster logs
–  Set your EC2 keypair (or create one)
–  Set default IAM roles for EMR service and EC2
profiles
–  Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 9 · PDF page 20**

```text
Launching a Spark Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS management
console
▪ Find the EMR service
▪ Click Create Cluster:
–  Name your cluster (e.g. spark)
–  Select Spark in the Applications list
–  Primary instance type: m4.large
–  Core instance type: m4.large
–  Remove Task 1 instance group
–  Under cluster scaling: set Core instance size to 2
–  Set Cluster termination as shown
–  Untick “Publish cluster-specific logs to S3” under
Cluster logs
–  Set your EC2 keypair (or create one)
–  Set default IAM roles for EMR service and EC2
profiles
–  Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 9 · PDF page 21**

```text
Launching a Spark Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS management
console
▪ Find the EMR service
▪ Click Create Cluster:
–  Name your cluster (e.g. spark)
–  Select Spark in the Applications list
–  Primary instance type: m4.large
–  Core instance type: m4.large
–  Remove Task 1 instance group
–  Under cluster scaling: set Core instance size to 2
–  Set Cluster termination as shown
–  Untick “Publish cluster-specific logs to S3” under
Cluster logs
–  Set your EC2 keypair (or create one)
–  Set default IAM roles for EMR service and EC2
profiles
–  Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 9 · PDF page 22**

```text
Launching a Spark Cluster on AWS EMR
▪ Start your Learner Lab, enter the AWS management
console
▪ Find the EMR service
▪ Click Create Cluster:
–  Name your cluster (e.g. spark)
–  Select Spark in the Applications list
–  Primary instance type: m4.large
–  Core instance type: m4.large
–  Remove Task 1 instance group
–  Under cluster scaling: set Core instance size to 2
–  Set Cluster termination as shown
–  Untick “Publish cluster-specific logs to S3” under
Cluster logs
–  Set your EC2 keypair (or create one)
–  Set default IAM roles for EMR service and EC2
profiles
–  Click Create cluster
▪ Wait until cluster status is: Waiting
```

**Week 9 · PDF page 23**

```text
Add SSH access to Master Node
▪On cluster page, search for Network and Security, EC2 security
groups, and open the Security Group
```

**Week 9 · PDF page 24**

```text
Add SSH access to MasterNode
▪On cluster page, go to Security Group for master(primary) node
▪Check ‘Inbound Rules’ for SSH traffic
– NOTE: If you have created a Hadoop cluster before, the same SG is used
▪If no SSH rule present, then add rule allowing SSH traffic from ‘My IP’
– If your IP changes due to different WiFi  network, this must be updated
```

**Week 9 · PDF page 25**

```text
SSH into master node (same as for Hadoop)
Use the Master public DNS  address –  note the hadoop  username
ssh-i path/to/your/privatekey.pemhadoop@master-public-dns
You may need to change the permission of your key (chmod  400)
k
```

**Week 9 · PDF page 26**

```text
From here
▪copy commands from the spark-cmds.txt  file (on Blackboard),
not this PDF!
```

**Week 9 · PDF page 27**

```text
PySpark: Start a new pyspark  shell session
▪In your SSH session, start the pyspark  shell (takes 20+ secs):
pyspark
```

**Week 9 · PDF page 28**

```text
PySpark: Import data into a Spark dataframe
▪ Populate a dataframe  with S3 data files (check that the upload to S3 is complete!)
from pyspark.sql  import SQLContext
sqlContext  = SQLContext  (sc)
df =
sqlContext.read.format  ('com.databricks.spark.csv  ').options(header='true',
inferschema  ='true').load(‘<your S3 URI for the data>')
Note: ignore the warnings
It may take a while to download
the dataset.
Remember: copy commands from the separate text file!
```

**Week 9 · PDF page 29**

Visual lookup: screenshot of the airline DataFrame schema. Dataset header is indexed below.

```text
PySpark: Display the inferred data schema
▪View the data schema inferred from the imported CSV files:
df.printSchema()
Data Columns of the DataFrame
```

**Week 9 · PDF page 30**

```text
PySpark: Define a new transformation
▪Define a transformation to find the average departure delay,
grouped by year:
from pyspark.sql.types  import FloatType
mean_annual_delay  = df.withColumn  ("DepDelay ",
df["DepDelay  "].cast( FloatType ())).select(['Year','  DepDelay ']).groupby ('Year')
.mean()
▪Run the transformation by requesting the top 10 results:
mean_annual_delay.show  (10)
```

**Week 9 · PDF page 31**

Visual lookup: screenshot of ten unordered yearly mean departure-delay records.

```text
PySpark: Top 10 results display
▪Once complete, the pyspark
shell displays a table of results
▪Note these are not ordered
```

**Week 9 · PDF page 32**

```text
PySpark: Export the results to a CSV file
▪ Here we export to default HDFS (Hadoop Distributed File System), but
we could also export to S3:
mean_annual_delay.write.save("mean-annual-delay", format="csv")
▪ Exit the pyspark  shell
spark.stop()
exit()
▪ Get the merged CSV files from HDFS to a single local file and display:
hdfs dfs  -getmerge  mean-annual -delay/part* ~/mean  -annual-delay.csv
cat ~/mean -annual-delay.csv
```

**Week 9 · PDF page 33**

```text
Spark Activity Challenge [optional]
▪Using either PySpark  or a Step Job, create a similar transformation to our
earlier departure delay configuration that:
– Analyses arrival delay data using Data Column: ArrDelay
– Groups this data by month and year
– Sorts output data by year then month using the .orderBy() method
– Outputs only the first 20 results
Answer is in the spark-cmds.txt  file
Note: there is a useful PySpark PDF CheatSheet  available from DataCamp.com
```

**Week 9 · PDF page 34**

```text
Remember to terminate your cluster!
…. and to delete your S3 bucket!
```

**Week 9 · PDF page 35**

```text
Week 10 Tasks
▪Coursework:
– Ensure you have access to the Learner Lab  [194056] and can run through
setup
▪DevOps & Agile
– Watch videos
▪Support:
– BB forum
– Office hour
```

#### Week 10 slides — 10 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 10/Slides.pdf>)

**Week 10 · PDF page 1**

```text
LSDE  Workshop
Week 10
Dr Sebastien Rochat
```

**Week 10 · PDF page 2**

```text
LearnerLab  good practices
▪ What should we explicitly close in the Learner Lab?
– Ensure any EC2 instances you wish to keep are stopped
– Terminate (Shut Down) any EC2 instances you do not need any longer
– Terminate any EMR clusters you were using
– These are terminated anyway at the end of the session, but do it yourself to
save credits!
– If your S3 bucket(s) contain many large temporary files, delete the files
– Beware of leaving the following running (these can be expensive):
➢ RDS service database clusters
➢ NAT Gateways in your VPCs
➢ VPC Endpoints (enabling private connections to AWS and other services)
```

**Week 10 · PDF page 3**

```text
LearnerLab  good practices
▪ Disable autoscaling at end
of each lab session:
– Desired capacity = 0
– Minimum capacity = 0
This saves credit and avoids multiple
instances from launching and terminating
when starting / stopping a lab session
```

**Week 10 · PDF page 4**

```text
Coursework tips
▪Format
There is no specific academic format that we expect you to use for
the report, but we do expect you to write clearly in a structured
manner using a system of headings and sub-headings, paragraphs,
figures with captions and references in the text, along with any
citations to external sources compiled in a reference list at the end of
each part as required.
```

**Week 10 · PDF page 5**

```text
Coursework tips
▪References
IMPORTANT: All text not originally created by you must be cited,
leading to a final numbered reference section (consistently  formatted
following for example IEEE, British Standard Numerical System, APA,
Harvard, etc.) to avoid accusations of plagiarism.
```

**Week 10 · PDF page 6**

```text
Support for the next ~2 weeks
-The feedback form: LSDE Feedback Form –  Fill in form
-Blackboard forum =>
-Book Office hours
Please don’t email individual lecturers unless very urgent
```

**Week 10 · PDF page 7**

Visual lookup: DevOps diagram labels collaboration, automation, reliability and consistency.

```text
Review of Cloud Concepts (DevOps)
```

**Week 10 · PDF page 8**

```text
Review of Cloud Concepts (DevOps)
▪ What do I actually need to learn?
– Agile vs. Waterfall Software Development
– Four key DevOps principles
➢ 1: Cross-functional Development & Operations Teams: communication, shared
ownership, reduced silos
•  Example: Amazon ‘2 pizza teams’
➢ 2: Frequent integration and automated delivery
•  Continuous Integration (CI) / Continuous Delivery or Deployment (CD)
➢ 3: Robust product releases and continuous feedback
•  Small, frequent releases; fail fast, monitor performance, integrated security and continuous
improvement
➢ 4: Consistent and reproducible environments
•  Development / Staging / Production environments
•  Infrastructure as Code (IaC): automated, repeatable provisioning and updates
```

**Week 10 · PDF page 9**

```text
Week 11 Tasks
▪Coursework:
– Ensure you get support on any topic needed before end of Week 11
▪Managing Big Data
– Watch videos
```

**Week 10 · PDF page 10**

```text
End of unit feedback
```

#### Week 11 slides — 20 pages

[Original Slides.pdf](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 11/Slides.pdf>)

**Week 11 · PDF page 1**

```text
LSDE Workshop
Week 11
Qiang Liu
```

**Week 11 · PDF page 2**

```text
Review of Cloud Concepts (Big Data 1)
▪ What do I actually need to learn?
– Definition of Big Data:
➢ Data > 1TB  in size where processing is a challenge due to:
• Volume (amount), Velocity(stream), Variety(form), Veracity(quality), Value(worth)
```

**Week 11 · PDF page 3**

```text
Review of Cloud Concepts (Big Data 2)
▪ What do I actually need to learn?
– Data Ingestion Types
➢ transactional  for highly structured data (e.g. database reads)
➢ filefor finite high-or semi-structured data (e.g. XML/JSON files or CSV/log files)
➢ stream  for semi-structured ‘infinite’ data (e.g. sensor output, website clickstreams, APIs)
```

**Week 11 · PDF page 4**

```text
Review of Cloud Concepts (Big Data 3)
▪ What do I actually need to learn?
– Terminology
➢  ETL:
• Extract, Transform, Load
➢  Data Warehouse:
• Extremely large database(s) for structured data used mainly for reporting, e.g. AWS RedShift
➢  Data Lake:
• Single massive storage container for (un)structured data accessed by many tools, e.g. AWS S3
Image: medium.com
```

**Week 11 · PDF page 5**

```text
Jupyter Notebooks
on AWS
Activity  (Optional)
```

**Week 11 · PDF page 6**

```text
Jupyter Notebooks in Amazon Sagemaker
▪Analyse and visualise data stored on S3 (requires Learner Lab)
▪Use the predefined ‘LabRole’ IAM role in Sagemaker
```

**Week 11 · PDF page 7**

```text
Create a Jupyter Notebook instance
▪Open the AWS Console from your running AWS Learner Lab
▪Navigate to Amazon Sagemaker (if AccessDeniedException, then choose
Amazon Sagemaker AI) > Notebooks > Notebooks instances
▪Click Create notebook instance  :
– Notebook instance name:  activity-nb
(or whatever you want to name it)
– Notebook instance type:  ml.t3.medium
– IAM role: LabRole
▪Click the  Create notebook instance  button
```

**Week 11 · PDF page 8**

```text
Access the Jupyter UI
▪Wait until your notebook has status InService (approx. 3 mins)
▪Click Open Jupyter (go to this new jupyter ‘home’ browser tab)
▪Click New > conda_python3 (go to this new notebook browser tab)
Note: For the following slides you need to reference the jupyter_cmds.txt file on the BB site
```

**Week 11 · PDF page 9**

```text
Create a line graph with Bokeh library
▪Click Untitled by the Jupyter logo and rename this as:
create_line_graph
▪Copy/paste Listing 1 from the jupyter_cmds.txt file into the first line
of the notebook as shown:
```

**Week 11 · PDF page 10**

Visual lookup: line plot in lines.html and notebook cell execution.

```text
Run the Notebook and view output
▪Review the code: it defines data, a
plot and a lines.html output file
▪After pasting the code, press
SHIFT+ENTER OR click: >| Run
– Note: ignore the
BokehDeprecationWarning  output
▪Click the earlier  Home Jupyter
browser tab and click  lines.html  ,
then Trust HTML
▪You should see this graph =>
```

**Week 11 · PDF page 11**

Visual lookup: inline fruit counts and grouped fruit-by-year bar charts.

```text
Create inline bar & grouped bar charts
▪Return to the create_line_graph
notebook browser tab
▪Copy/paste Listing 2 from the
jupyter_cmds.txt file into the next
empty line of the notebook then run it.
A bar chart is displayed =>
▪Copy/paste Listing 3 from the file into
the next empty line and run it.
A grouped bar chart is displayed =>
▪Press CTRL+s (CMD+s on Mac) to
save the Notebook
```

**Week 11 · PDF page 12**

```text
Download a data file from S3
▪Return to the Home Jupyter browser tab
▪Click New > Terminal to open a browser-based CLI to your instance
▪Copy/paste the S3 copy command from jupyter_cmds.txt into the
Terminal window.
[This downloads a 78MB CSV file from S3 containing taxi ride data]
▪Close the Terminal window when this is complete
```

**Week 11 · PDF page 13**

Visual lookup: taxi scatter plot with passenger count and total amount.

```text
Create a new notebook to display CSV data
▪On the Home Jupyter tab launch a
new conda_python3 notebook
▪Name this notebook:
create_graph_from_csv
▪Copy/paste Listing 4 from
jupyter_cmds.txt into the notebook
and run
▪Check for the taxidata.html output
file on the Home page tab
```

**Week 11 · PDF page 14**

```text
Finally – Terminate Your Resources!
▪Navigate to Amazon Sagemaker > Notebook > Notebook instances
▪Select your notebook and go to  Actions > Stop
▪Once stopped, go to  Actions  > Delete
▪Costs of running  Sagemaker  Studio Notebooks are shown on this page:
https://aws.amazon.com/sagemaker/pricing/
▪Note: Notebook instances are not automatically stopped or restarted by the
Learner Lab
```

**Week 11 · PDF page 15**

```text
LSDE Wrap-up
```

**Week 11 · PDF page 16**

```text
Coursework Part 2
▪Do include more screenshots if necessary, but only if relevant
▪NO changes to the application code are allowed!
– Task D (Optimisation) must still use the original WordFreq application in
your architectural solution
▪Ensure you include the username/password to your AWS Academy
account in your report
```

**Week 11 · PDF page 17**

```text
Coursework Submission
▪Deadline at 1pm on 8th December 2026
▪Submit your .pdf report. The name of the file is your username.
▪Submit to the submission point on the BlackBoard site
– Unit Assessment
▪Please make sure you submit to the correct submission point!!!
```

**Week 11 · PDF page 18**

```text
Learner Labs
▪Your Learner Lab can be used until Jan 2027 OR credit=0
▪Further accounts will be made available for later units
```

**Week 11 · PDF page 19**

```text
And Finally…
▪THANK YOU to Jin, Mo, Qiang, Sebastien and our TAs
▪And to the 2026/27 Cohorts for all your enthusiasm and support!
…and Good Luck with all the Coursework!!
```

**Week 11 · PDF page 20**

```text
Q&A session
```

### HTML lab handouts

The following text retains the lab instructions and sample commands. The original HTML has the interactive checklist, layout and embedded examples.

#### Week 3 lab text

[Original Lab.html](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 3/Lab.html>)

```text
Lab Practical: Virtual Private Cloud (VPC)
Lab sections
Overview
Part 1: Public subnet
Create the VPC
Check the VPC
Security group
Launch web server
Test web server
Part 2: Private subnet
Reflection
Clean-up
0 of 8 steps done
Dr Mohammad Golbabaee - Large Scale Data Engineering / Data Engineering at Scale · AWS Fundamentals
Lab Practical: Virtual Private Cloud (VPC)
In this lab you will create and configure a VPC that hosts web servers on EC2 instances. Follow the steps in order. Questions marked Question are for you to answer as you go.
Part 1 – Public subnetLaunch a web server in a public subnet and access it with an HTTP request.
Part 2 – Private subnetLaunch a second web server in a private subnet and check whether you can reach it the same way.
By the end of this lab you will be able to:
Create a VPC with public and private subnets across two Availability Zones.
Explain the difference between a public and a private route table.
Configure a security group that allows HTTP traffic.
Launch EC2 instances into specific subnets and explain why one is reachable from the internet and the other is not.
The architecture you will build. The exact CIDR ranges in your console may differ slightly; this is for orientation only.
Part 1: Create the VPC and launch a web server in a public subnet
1
Start the lab
Done
Start the Sandbox Lab.
Open the AWS Management Console.
2
Create the VPC
Done
In the console, go to VPC → Create VPC, then configure:
Setting | Value
Resources to create | VPC and more
Name tag auto-generation | Keep Auto-generate selected, but change the value from project to workshop
IPv4 CIDR block | 10.0.0.0/16
IPv6 CIDR block | No IPv6 CIDR block
Number of Availability Zones | 2
Number of public subnets | 2
Number of private subnets | 2
NAT gateways | In 1 AZ
VPC endpoints | None
DNS options | Enable both DNS hostnames and DNS resolution
Question: Why do we need two Availability Zones?
Customize the subnet CIDR blocks. Expand Customize subnets CIDR blocks and change the size of every subnet from /20 to /24:
Subnet | Availability Zone | New CIDR size
Public | us-east-1a | /24
Public | us-east-1b | /24
Private | us-east-1a | /24
Private | us-east-1b | /24
Click Create VPC and wait until all resources have been created.
3
Check your VPC
Done
Click View VPC. You should see a VPC named workshop-vpc.
In the left menu, click Subnets.
How many subnets with a name starting with workshop-subnet- do you have?
Identify the Availability Zone of each subnet. Notice that each AZ has one public and one private subnet.
In the left menu, click Route tables. Open the Routes tab of both workshop-rtb-public and workshop-rtb-private.
Question: What is the difference between the public route table and the private route table?
Hint: compare the Target of the 0.0.0.0/0 route in each table.
Note: Auto-generated names include the AZ and a number, for example workshop-subnet-public1-us-east-1a. Use the names shown in your console when selecting resources in later steps.
4
Create a security group
Done
In the VPC console, click Security groups → Create security group.
Set the basic details:
Setting | Value
Security group name | Web_security_group
Description | Enable HTTP access
VPC | workshop-vpc
Under Inbound rules, click Add rule and set:
Type | Protocol / Port | Source
HTTP | TCP / 80 | Anywhere-IPv4 ( 0.0.0.0/0 )
Click Create security group.
5
Launch a web server in the public subnet
Done
Go to EC2 → Launch instance and configure:
Setting | Value
Name | My Web Server
AMI | Amazon Linux 2023 kernel 6.18, the default
Instance type | t3.micro
Key pair | vockey
Under Network settings → Edit:
Setting | Value
VPC | workshop-vpc
Subnet | Public workshop-subnet-public1-us-east-1a
Auto-assign public IP | Enable
Security group | Select existing security group → Web_security_group
Under Advanced details, scroll to the User data box and paste this script:
#!/bin/bash
yum -y install httpd
systemctl enable httpd
systemctl start httpd
echo '<html><h1>Hello From Your Web Server! (Welcome to your first webpage)</h1></html>' > /var/www/html/index.html
Then click Launch instance.
6
Test the web server
Done
Click View all instances.
Wait until My Web Server shows 2/2 checks passed in the Status check column.
Select My Web Server.
On the Details tab, copy the Public IPv4 DNS value.
Open a new browser tab, paste the value, and press Enter.
Expected result: you see the page "Hello From Your Web Server! (Welcome to your first webpage)".
Tip: make sure the address starts with http://, not https://. Some browsers switch to HTTPS automatically, and this server does not support it.
Part 2: What happens if the web server is in a private subnet?
7
Launch a second server in the private subnet
Done
Go to EC2 → Launch instance and configure:
Setting | Value
Name | Test Server
AMI | Amazon Linux 2023 kernel 6.18, the default
Instance type | t3.micro
Key pair | vockey
VPC | workshop-vpc
Subnet | Private workshop-subnet-private1-us-east-1a
Auto-assign public IP | Enable
Security group | Select existing security group → Web_security_group
Under Advanced details, paste this into the User data box:
#!/bin/bash
yum -y install httpd
systemctl enable httpd
systemctl start httpd
echo '<html><h1>Hello From Your Web Server! (Welcome to your 2nd webpage)</h1></html>' > /var/www/html/index.html
Click Launch instance, then wait until Test Server shows 2/2 checks passed.
8
Test the second web server
Done
Select Test Server and copy its Public IPv4 DNS value from the Details tab.
Open a new browser tab, paste the value, and press Enter.
Question: Can you see your 2nd webpage? Why or why not?
Reflection questions
Use what you observed in the route tables to answer these.
Both servers use the same security group, which allows HTTP from anywhere. Why is only one of them reachable from the internet?
Which component gives a subnet a direct route to the internet?
What is the purpose of the NAT gateway in this architecture, and why is it placed in a public subnet?
Why is it good practice to place databases and backend services in private subnets?
Clean-up
If you are not using the Sandbox Lab environment, delete the resources in this order to avoid charges:
Terminate both EC2 instances (My Web Server and Test Server).
Delete the NAT gateway and release its Elastic IP.
Delete the VPC. This also removes the subnets, route tables and internet gateway.
Delete Web_security_group if it still exists.
```

#### Week 4 lab text

[Original Lab/Lab.html](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 4/Lab/Lab.html>)

```text
Lab Practical: Connecting to a Linux Instance (EC2)
Lab sections
Overview
1 · Start the lab
2 · Launch the instance
3 · Access the web server
4 · Connect via SSH
5 · Modify the web server
6 · Check the update
Troubleshooting
Reflection
0 of 6 steps done
Large Scale Data Engineering / Data Engineering at Scale · AWS Fundamentals
Lab Practical: Connecting to a Linux Instance
Dr Mohammad Golbabaee
In this lab you will launch an Amazon EC2 instance running Linux, open its web page in a browser, and then connect to the instance remotely using SSH (Secure Shell) to edit the website from the command line. Please follow the steps carefully and in order.
Web access (HTTP)Anyone can request the web page over port 80. This is what your browser uses.
Remote access (SSH)You log in to the server's command line over port 22, using a private key file instead of a password.
By the end of this lab you will be able to:
Launch an EC2 instance with a key pair and a security group.
Explain what a key pair and a security group are used for.
Connect to a Linux instance via SSH, using the browser-based console and an SSH client.
Edit a file on the server with a command-line text editor and see the change live.
What you will build. The security group allows two kinds of traffic in: HTTP (for the web page) and SSH (for remote login).
1
Start the lab
Done
Start the Sandbox Lab.
Open the AWS Management Console.
2
Launch an EC2 instance
Done
Go to EC2 → Launch instance and configure:
Name and instance details
Setting | Value
Name | First_web_server
AMI | Amazon Linux 2023 (kernel 6.18), the default
Instance type | t3.micro
Key pair
Click Create new key pair and enter:
Setting | Value
Key pair name | key_pair_web_server
Key pair type | RSA
Private key file format | .pem (Windows users: choose .ppk if you are going to use PuTTY)
Keep it safe: your key pair file (.pem or .ppk) is downloaded to your laptop when you create it. This is the only time you can download it, and anyone who has the file can log in to your instance.
Network settings — click Edit
Setting | Value
VPC | Work VPC
Subnet | Public Work Public Subnet
Auto-assign public IP | Enable
Firewall (security group) | Create security group
For the new security group, enter:
Setting | Value
Security group name | my_web_server_group
Description | allow SSH and HTTP connection
The security group needs two inbound rules:
Rule | Type | Protocol / Port | Source type
1 | SSH | TCP / 22 | Anywhere
2 | HTTP | TCP / 80 | Anywhere
The SSH rule is added by default. Click Add security group rule to add the HTTP rule.
Good to know: allowing SSH from Anywhere is fine for a short-lived lab. In a real system you would restrict SSH to your own IP address or your organisation's network.
Advanced details
Scroll to the User data box and paste this script. It installs the Apache web server and creates a simple home page when the instance first starts:
#!/bin/bash
yum -y install httpd
systemctl enable httpd
systemctl start httpd
echo '<html><h1>Hello From Your Web Server! (Welcome to your first webpage)</h1></html>' > /var/www/html/index.html
Then click Launch instance.
3
Access your web server
Done
Click View all instances.
Wait until First_web_server shows 3/3 checks passed in the Status check column.
Select First_web_server.
On the Details tab, copy the Public IPv4 DNS value.
Open a new browser tab, paste the value, and press Enter.
Expected result: you see the page "Hello From Your Web Server! (Welcome to your first webpage)".
Tip: make sure the address starts with http://, not https://. Some browsers switch to HTTPS automatically, and this server does not support it.
4
Connect to your Linux instance via SSH
Done
SSH lets you log in to the server's command line. You will use the username ec2-user, the default user on Amazon Linux. There are two ways to connect. Complete Way 1 first.
Way 1: Via the AWS / EC2 console (in your browser) Start here
Select the instance and click Connect in the EC2 console.
On the Connect to instance page, choose the connection type that opens a terminal in the browser (EC2 Instance Connect).
For Connect using a Public IP, choose the IPv4 address.
Username: ec2-user
Click Connect.
Way 2: Using an SSH client on your own PC Try after Way 1
Make sure you have a Secure Shell (SSH) client installed. Linux and macOS have the ssh command built in. On Windows, use PuTTY or a similar client.
Linux / macOS
Open a Terminal and go to the folder containing your key file. Run this command so that only you can read the private key file (SSH refuses keys that other users can read):
chmod 400 key_pair_web_server.pem
Connect to the instance. Replace the path with the location of your key file, and the placeholder with your instance's Public IPv4 DNS (from Step 3):
ssh -i /path/to/key_pair_web_server.pem ec2-user@<instance-public-dns-name>
For example: ssh -i ~/Downloads/key_pair_web_server.pem ec2-user@ec2-3-90-12-34.compute-1.amazonaws.com
The first time you connect, SSH asks whether you trust the host. Type yes and press Enter.
For detailed guidance, see the section "Connect using an SSH client" in the AWS documentation.
Windows (PuTTY)
Configure your SSH client with the instance's Public DNS, the username ec2-user, and your key pair file (the .ppk file for PuTTY). For detailed guidance, follow the AWS guide for connecting from Windows.
Check that you are connected
If the connection is successful, your terminal window shows a welcome message and a prompt similar to this:
Terminal output (example)   ,     #_
~\_  ####_        Amazon Linux 2023
~~  \_#####\
~~     \###|       https://aws.amazon.com/linux/amazon-linux-2023
~~       \#/ ___
~~       V~' '->
~~~         /
~~._.   _/
_/ _/
_/m/'
Last login: Sun Oct 11 21:25:46 2026 from 18.206.107.27
[ec2-user@ip-10-0-0-102 ~]$
Reading the prompt: ec2-user is who you are logged in as, ip-10-0-0-102 is the server's private IP address inside the VPC, and ~ means you are in your home folder. Your date and IP address will differ.
5
Modify your web server
Done
In your SSH terminal window:
Find the web page file
The web server serves files from /var/www/html. Go to that folder:
cd /var/www/html
Optionally, run ls to list the folder contents. You should see index.html.
Edit index.html
Open the file in the nano text editor:
sudo nano index.html
Why sudo? The file belongs to the administrator (root), so a normal user cannot change it. sudo runs the command with administrator rights.
In nano, change Hello From Your Web Server! (Welcome to your first webpage) to:
Hello From Your Web Server! (This is the updated version)
Save and exit nano:
press Ctrl+O (write the file), then Enter (confirm the file name), then Ctrl+X (exit).
Optionally, check your change by printing the file:
cat index.html
Tip: keep the <html><h1> and </h1></html> tags around the text so the page still displays correctly. Only change the words inside.
6
Access your website again
Done
Go back to the browser tab with your web page.
Refresh the page.
Expected result: the page now shows "Hello From Your Web Server! (This is the updated version)". You changed a live website from the command line.
Still seeing the old text? Do a hard refresh (Ctrl+F5, or Cmd+Shift+R on a Mac), and check that you saved the file in nano.
Troubleshooting SSH
"WARNING: UNPROTECTED PRIVATE KEY FILE!"
The key file can be read by other users. Run chmod 400 key_pair_web_server.pem and try again.
"Permission denied (publickey)"
Check that you are using the username ec2-user (not root or ubuntu) and the key file you created for this instance.
"Connection timed out"
Check that the security group has an inbound SSH rule (TCP port 22), that you used the instance's current public DNS or IP, and that the instance is running with 3/3 checks passed.
The web page does not load but SSH works
Check that the security group has an inbound HTTP rule (TCP port 80), and that the address starts with http://.
Reflection questions
What is the difference between what port 22 and port 80 are used for in this lab?
Why does SSH use a key pair instead of a password, and what could go wrong if someone else gets your .pem file?
Why did you need to chmod 400 the key file?
In the lab, SSH was open to Anywhere. What would you change for a production server?
```

#### Week 5 lab text

[Original Lab.html](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 5/Lab.html>)

```text
AWS lab practical: S3 and RDS
Lab sectionsBefore you startActivity 1 · S3Activity 2 · RDSCleanupTroubleshooting
0 of 17 steps done
Large Scale Data Engineering / Data Engineering at Scale
AWS lab practical
S3 and RDS
Store files, grant an EC2 instance access, and import CSV data into a relational database.
Before you start
Start the Cloud Academy Sandbox lab and open its AWS Management Console. Use the sandbox account provided for the course.
Download Bristol.txt and AMZN.csv from Blackboard to your computer. Use the supplied CSV so its format matches the instructions.
Choose the sandbox’s permitted AWS Region and use it for all resources. Record your bucket names, EC2 public address, RDS endpoint and database username. Keep private keys and passwords secure.
Console labels, available instance sizes and permissions may vary. If the sandbox blocks an action, ask your demonstrator.
Where to run each command
Label | Where it runs
Your computer | Terminal, PowerShell or PuTTY on your own computer.
EC2 terminal | The Linux shell after you connect to EC2 using SSH.
MySQL prompt | The mysql> or MariaDB […]> prompt after you connect to RDS. End SQL statements with a semicolon.
Replace placeholders such as YOUR_BUCKET_NAME, EC2_PUBLIC_ADDRESS and RDS_ENDPOINT with your own values. Do not type angle brackets or shell/SQL prompt symbols. File names are case-sensitive on Linux.
Activity 1
Access files in S3
Learning outcomes: create a bucket; distinguish public object access from IAM access; copy files between S3 and EC2.
The main exercise makes a text file readable through its Object URL.  An optional website extension is included below.
Part A · Create a bucket and test public access
1Create the bucket and upload Bristol.txt Done
In the AWS console, open S3 → Create bucket.
Choose a General purpose bucket and enter a globally unique name, for example bristol-s3-lab-yourinitials-randomsuffix. Use lowercase letters, numbers and hyphens.
Keep the remaining settings at their defaults and create the bucket.
Open the bucket and select Upload → Add files. Choose Bristol.txt, then select Upload.
Open the uploaded object, copy its Object URL, and open it in a private/incognito browser window to test anonymous access.
Checkpoint: AnAccessDenied response is expected. New buckets and objects are private by default.
2Allow public access for this demonstration Done
Return to the bucket and open Permissions.
Under Block public access (bucket settings), select Edit, clear Block all public access, save and confirm the change.
Under Object Ownership, select Edit → ACLs enabled. Keep Bucket owner preferred if prompted, acknowledge the change and save.
Refresh the Object URL in your private/incognito browser window.
Question: Is Bristol.txt readable yet? Explain why allowing public permissions is different from granting them.
This ACL exercise uses only a non-sensitive teaching file. For real scenarios, AWS recommends keeping ACLs disabled and using policies for most access control.
3Grant public read permission to Bristol.txt Done
In the bucket’s Objects tab, select Bristol.txt.
Choose Actions → Make public using ACL and confirm.
Refresh the Object URL in the private/incognito browser window.
Checkpoint: the browser should display or download the file. The object has public read permission, and the effective Block Public Access settings allow that permission. This does not grant public access to list the bucket or upload files.
Optional extension · Host an actual static webpage
Create a file named index.html on your computer containing the code below. Upload it to the same bucket and make this object public using the same ACL steps.
File contents · index.html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>My S3 website</title></head>
<body><h1>Hello from S3!</h1><p>My first cloud webpage.</p></body>
</html>
Open your bucket, then Properties → Static website hosting → Edit. Enable hosting, choose Host a static website, set the index document to index.html and save. Open the Bucket website endpoint shown in this section. S3 website endpoints use HTTP; the Object URL and website endpoint are different.
Part B · Access S3 from EC2 using an IAM role
4Launch an EC2 instance Done
Open EC2 → Instances → Launch instances and use these settings:
Setting | Value
Name | s3-rds-lab
AMI | Amazon Linux 2023
Instance type | t3.micro , if permitted by the sandbox
Key pair | Create and download a key pair: .pem for OpenSSH on macOS, Linux or Windows; .ppk for PuTTY. Windows can use either client.
Network and security group | Make sure SSH, TCP, port 22 are allowed from Anywhere.
IAM instance profile | Leave unset initially, you will observe the effect of attaching a role.
Launch the instance. Wait until it is Running and its status checks pass. Record its public IPv4 address or public DNS name.
5Connect to EC2 using SSH Done
On a Mac open a terminal on your computer, move to the folder containing the key, and connect. On macOS/Linux, restrict the key permissions first:
Your computer · macOS / Linux
chmod 400 your-key.pem
ssh -i "your-key.pem" ec2-user@EC2_PUBLIC_ADDRESS
On a PC, with PuTTY: enter ec2-user@EC2_PUBLIC_ADDRESS as the host, keep port 22 and SSH selected, then choose your .ppk file under Connection → SSH → Auth → Credentials. Select Open.
On the first connection, you may be asked to confirm the host fingerprint. Once connected, subsequent shell commands run on EC2.
6Try to list your S3 buckets before attaching a role Done
Run the following command in your terminal, to list your S3 buckets
EC2 terminal
aws s3 ls
Question: Does the command list buckets, or report missing credentials / denied access? A public Object URL does not give EC2 authenticated permission to list buckets.
7Attach the IAM role and retry Done
In the EC2 console, select the instance.
Choose Actions → Security → Modify IAM role.
Select EMR_EC2_DefaultRole, which is the role provided for your sandbox, and save.
Then you can retry the commands below.
EC2 terminal
aws s3 ls
aws s3 ls s3://YOUR_BUCKET_NAME/
An instance role provides temporary credentials. Its policies determine whether EC2 can list, read, write and delete objects. The named EMR role is sandbox-specific and may not include every permission needed here; an AccessDenied result needs a role/policy check.
8Download, copy and upload the file Done
EC2 terminal
aws s3 cp s3://YOUR_BUCKET_NAME/Bristol.txt .
ls -l Bristol.txt
cp Bristol.txt Bristol_copy.txt
aws s3 cp Bristol_copy.txt s3://YOUR_BUCKET_NAME/
aws s3 ls s3://YOUR_BUCKET_NAME/
The final . in the download command means the current directory. The Linux cp command makes a local copy; aws s3 cp transfers data to or from S3.
Checkpoint: refresh the S3 console. You should see both files (Bristol and Bristol_copy) in your S3 bucket. The uploaded copy is private by default; it does not inherit the original object’s public ACL.
9Explore the empty-bucket command Done
Preview which objects would be removed:
EC2 terminal
aws s3 rm s3://YOUR_BUCKET_NAME/ --recursive --dryrun
When you have finished checking your results, remove the objects from your bucket.
EC2 terminal
aws s3 rm s3://YOUR_BUCKET_NAME/ --recursive
--recursive removes objects under the bucket prefix. It does not delete the bucket itself.
You can now delete the bucket itself from the S3 console.
Activity 2
Import finance data into RDS for MySQL
Learning outcomes: move a private CSV from S3 to EC2; connect to RDS; define a table; import, query and update records.
Private S3 bucket → CSV on EC2 → MySQL table in RDS
Reuse the EC2 instance and IAM role from Activity 1 if they are still running. Otherwise launch an instance with the same settings and select the approved IAM instance profile under Advanced details. SSH connects you to EC2; the MySQL client on EC2 then connects to RDS over port 3306.
1Check and upload the CSV Done
Open AMZN.csv from Blackboard in a text editor or spreadsheet viewer.
Confirm there are seven columns in this order: Date,Open,High,Low,Close,Adj Close,Volume. Dates should use YYYY-MM-DD, and numeric values should not contain thousands separators.
Create a new private S3 bucket with a unique name. Keep ACLs disabled and Block all public access enabled.
Upload AMZN.csv. Record its S3 URI, for example s3://YOUR_DATA_BUCKET/AMZN.csv.
Use the Blackboard dataset for this exercise. A CSV from another provider may have a different column order or number; if using another table, adapt the table/import mapping before loading it. Public access is unnecessary because EC2 uses its IAM role.
2Copy the file to EC2 and inspect it Done
EC2 terminal
aws s3 cp <s3 URI> .
Check the header and sample rows before proceeding. For a simple CSV with one record per line, the line count should be the number of data rows plus one header line.
EC2 terminal
ls -lh AMZN.csv
head -n 5 AMZN.csv
wc -l AMZN.csv
3Create an RDS for MySQL instance Done
In the console, open Aurora and RDS → Databases → Create database. Chose full configuration and use the settings below.
Setting | Value / instruction
Engine options | MySQL
Template and availability | Free tier template. Choose Single-AZ DB instance .
DB instance identifier | Optionally, modify the name of your DB instance, for example finance-lab-db
Credentials | Choose self-managed credentials. Set a master username (for example labadmin ) and a strong password . Record both securely.
Instance class | Burstable classes → db.t4g.micro
Storage | General Purpose SSD (gp3), 20 GiB .
Connectivity | Connect to an EC2 compute resource ; select your lab EC2 instance in the same Region and VPC.
Public access and security groups | Keep RDS not publicly accessible . Under VPC security group keep chose existing ticked to use the security group that was created with the EC2 instance. Confirm inbound MySQL, TCP 3306 , is allowed from the EC2 security group.
Encryption and backups | Under Additional configuration , untick Enable encryption and Enable automated backup .
Select Create database. Wait until the status is Available. Open the instance’s Connectivity & security tab and copy the Endpoint (a hostname, without a URL scheme or port).
4Connect to your RDS DB instance Done
You need to create a SSH tunnel as a safety feature, as you cannot connect directly to your DB instance.
On a Mac open a terminal on your computer, and type the following command:
terminal
ssh -i [your-AWS-EC2-keypair].pem -L 3306:[your-RDS-endpoint]:3306 ec2-user@[your-EC2-instance-ip]
For Windows using PuTTy:
Open Putty.
Session → Host name:ec2-user@[instance-public-DNS]
SSH → Auth → Credential: upload your .ppk key file.
SSH → Tunnels: Source port: 3306; Destination: [your-RDS-endpoint]:3306.
5Install the SQL client and connect from EC2 Done
Install a SQL client on your EC2 instance:
EC2 terminal
sudo dnf install -y mariadb105
Access your SQL database instance:
EC2 terminal
mysql -h [your-RDS-endpoint] -P 3306 -u [your-RDS-username] -p
Enter your database password when prompted. Password characters are not shown as you type. The client now runs on EC2 and sends SQL to RDS; it does not log into the RDS operating system.
6Create a database and table Done
First, create a databse on your SQL DB instance:
MySQL prompt
CREATE DATABASE [name_database];
Then you are going to use this database:
MySQL prompt
USE [name_database];
Create a table in your database:
MySQL prompt
CREATE TABLE [name_table] (
date DATE PRIMARY KEY,
open DECIMAL(10, 2) NOT NULL,
high DECIMAL(10, 2) NOT NULL,
low DECIMAL(10, 2) NOT NULL,
close DECIMAL(10, 2) NOT NULL,
adj DECIMAL(10, 2) NOT NULL,
volume DECIMAL(10,2) NOT NULL
);
7Import AMZN.csv Done
Run this statement to import your CSV data from your EC2 instance into the table:
MySQL prompt
LOAD DATA LOCAL INFILE 'AMZN.csv'
INTO TABLE [name_table]
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
;
Check the contents of the table:
MySQL prompt
SELECT * FROM [name_table];
Checkpoint: compare the imported row count with the CSV’s data-row count. Confirm dates, prices and volumes look correct. Do not repeatedly import the same CSV into a populated table: its date primary key will create duplicate-key conflicts.
8Query and modify a record Done
Choose a date that actually exists in your dataset, for example '2021-10-15'. The following commands gets you the data for that particular date:
MySQL prompt
SELECT * FROM [name_table]
WHERE date = '2021-10-15';
Then you can update data into the table:
MySQL prompt
UPDATE [name_table]
SET open = 1000.00, close = 1100.00
WHERE date = '2021-10-15';
To see the result of your modification, type:
MySQL prompt
SELECT * FROM [name_table]
WHERE date = '2021-10-15';
To leave the SQL prompt:
MySQL prompt
EXIT;
Finish and clean up
Close your resources and follow the sandbox’s cleanup/end-lab instructions. (that's good practice, even if in this case, shutting the dansbox will terminate all your resources automatically!)
Close your database client and any optional SSH tunnel.
Delete only your lab RDS instance. For disposable teaching data, skip the final snapshot and retained automated backups.
Terminate your lab EC2 instance.
Empty and delete your lab S3 buckets.
End the sandbox lab using Cloud Academy’s controls.
Troubleshooting
Symptom | Check
S3 Object URL says AccessDenied | Use the correct object URL; check its public-read ACL, Object Ownership and effective Block Public Access settings.
AWS CLI cannot find credentials | Check that an approved IAM instance profile is attached to EC2. Wait briefly and retry.
SSH times out | Check the EC2 address, running status, internet route, public IP and inbound port 22 rule. Your public source IP may have changed.
SSH says Permission denied (publickey) | Use ec2-user , the key matching the instance and the correct key format/client.
MySQL connection times out | Wait for RDS to be available. Check endpoint, Region/VPC and RDS inbound port 3306 from the EC2 security group.
MySQL says Access denied for user | Check the RDS master username and password, rather than your AWS console credentials.
CSV cannot be found / import warnings | Check the absolute file path on the computer running the SQL client, CSV header/order, date format, line endings and duplicate dates.
SQL waits at a continuation prompt | Complete the statement with ; . Use straight quotes. Enter \c to cancel an unfinished statement.
AWS reference guides
Console terminology and service details checked against AWS documentation, 12 October 2026. Sandbox-specific permissions and resource availability must be confirmed locally.
S3 public access and recommended policy-based permissions
Configure an S3 static website
Create and connect to RDS for MySQL
Import flat files into RDS for MySQL
Aurora query editor requirements
AWS fundamentals · Student lab handout
```

#### Week 7 lab text

[Original Lab.html](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/Lab.html>)

```text
AWS lab practical: ELB, Auto Scaling and Monitoring
Lab sectionsBefore you startActivity 1 · ELBActivity 2 · Auto ScalingTroubleshootingCleanup
0 of 17 steps done
Large Scale Data Engineering / Data Engineering at Scale
AWS lab practical: ELB, Auto Scaling and Monitoring
Experiment with a load balancer and observe the effects of auto-scaling
Before you start
This practical explores how AWS distributes web requests across servers and adjusts EC2 capacity in response to monitored activity. Work through each activity in order.
Before you begin: Use the AWS environment specified in the instructions. Activity 1 refers to a Sandbox Lab; Activity 2 refers to a Learner Lab. AWS console wording, IAM permissions, available instance types and region availability can vary between each environment.
Costs and cleanup: EC2 instances, Application Load Balancers, detailed monitoring and other resources may incur charges outside a course-provided environment. In the Learner Lab, delete the resources you create at the end; stopping instances alone does not remove all costs. (The Sandbox terminates all resources at the end of your session).
Activity 1
Distribute web traffic using an Application Load Balancer
Learning goals: Launch two web servers in different Availability Zones, register them as targets, observe traffic distribution, and investigate what happens when one server becomes unavailable.
1Open AWS and confirm the region Done
Start the Sandbox Lab and open the AWS Management Console.
Choose US East (N. Virginia), us-east-1 in the region selector. The AZ names below apply to this region.
Open EC2 → Instances → Launch instances.
2Launch web server 1 Done
Setting | Value
Name | webserver-1
AMI | Amazon Linux 2023 AMI
Instance type | t3.micro
Key pair | vockey
VPC (open the Network settings tab) | Default VPC
Subnet | Select subnet in us-east-1a
Public IP | Enable auto-assign public IPv4 if needed
Security group | Create or choose one allowing inbound HTTP TCP 80 for this exercise
Under Advanced details → User data, paste:
Command / script
#!/bin/bash
dnf install -y httpd
systemctl enable --now httpd
echo '<html><h1>Hello From Your Web Server! (This is the response from webserver 1)</h1></html>' > /var/www/html/index.html
Choose Launch instance. Wait for the instance to enter the Running state and pass status checks.
3Launch web server 2 Done
Repeat the launch process with the same settings, except:
Name: webserver-2
Subnet: default subnet in us-east-1b
User data:
Command / script
#!/bin/bash
dnf install -y httpd
systemctl enable --now httpd
echo '<html><h1>Hello From Your Web Server! (This is the response from webserver 2)</h1></html>' > /var/www/html/index.html
4Verify both servers Done
In EC2 → Instances, select each instance and copy its Public IPv4 address.
Open http://PUBLIC_IP in a browser (use HTTP, not HTTPS).
Confirm that each server displays its own message.
Checkpoint: You can see the message for webserver 1 and the different message for webserver 2.
If the page does not load, verify the instance has a public IP, HTTP port 80 is permitted, and the user-data installation completed. Also make sure your browser is opening the address as http://.... and NOT https://....
5Create the target group Done
Go to EC2 → Target Groups → Create target group.
Target type: Instances; name: MyELBGroup; protocol HTTP; port 80; VPC: default.
Keep the default HTTP health-check path /.
Click Next, select both web servers, choose Include as pending below, click Next again, and create the target group.
6Create the Application Load Balancer Done
Go to EC2 → Load Balancers → Create load balancer → Application Load Balancer.
Name: MyELB; scheme: Internet-facing; IP address type: IPv4.
Network: default VPC; select subnets in us-east-1a and us-east-1b.
Choose an ALB security group that allows inbound HTTP TCP 80. You should select the security group(s) created of your instances.
Listener: HTTP:80; default action: forward to MyELBGroup.
Review and choose Create load balancer.
Wait until the ALB is Active and both registered targets are Healthy in the target group. This make take a few minutes.
7Test routing and failure behaviour Done
Copy the load balancer's DNS name from its details and open http://ALB_DNS_NAME.
Refresh several times. You should normally see responses from both web servers, although strict alternation is not guaranteed.
In EC2 → Instances, stop webserver-1 (do not terminate it yet).
Allow time for target health checks to detect the failure; refresh the ALB page several times.
Expected result: Once the first target is marked unhealthy, requests should be served by webserver 2, provided it remains healthy.
Reflection: Why does the application remain available after one EC2 instance stops? What might happen if both targets become unhealthy?
Activity 2
Auto Scaling with CloudWatch monitoring
Learning goals: Create a reusable EC2 image and launch template, configure an Auto Scaling group, generate some activity, and examine scaling alarms and policies.
Important prerequisite: The original exercise refers to two Python files but does not supply their contents. You will need the files from your lecturer. Also, the S3 ListBuckets CallCount metric is not necessarily available as a standard selectable CloudWatch metric. This activity requires a metric-producing mechanism (for example, CloudTrail API activity delivered to CloudWatch Logs with a metric filter, or a custom CloudWatch metric). Simply running Boto3 list_buckets does not automatically create the specified CloudWatch alarm metric. Confirm the metric and permissions before proceeding with alarm setup.
1Launch the source EC2 instance Done
Start the Learner Lab and open the AWS Management Console.
Open EC2 → Launch instances.
Choose Amazon Linux 2023 AMI and t3.micro.
Create a key pair and download its private key: .pem for OpenSSH or .ppk for PuTTY. Keep it securely.
Choose a security group that permits SSH (TCP 22) from Anywhere. Note: in a real-life scenario you may want to select access from your own IP address only; to simplify this exercice we keep access from Anywhere here.
Under Advanced details → IAM instance profile, select EMR_EC2_DefaultRole . The role must have the permissions required to list S3 buckets and read the exercise objects.
Launch the instance and wait until it is running.
2Create an AMI Done
Select the instance in EC2 → Instances.
Choose Actions → Image and templates → Create image.
Name the image AS_activity_img and create it.
Wait until the image status is Available under AMIs.
3Create a launch template Done
Open EC2 → Launch Templates → Create launch template.
Name: AS_template; AMI (under My AMIs): AS_activity_img; instance type: t3.micro.
Select your key pair and the source instance's security group.
Under Advanced details, select the same IAM instance profile as before and enable Detailed CloudWatch monitoring.
Create the launch template.
4Create the Auto Scaling group Done
Setting | Value
Group name | my-activity-ASG (no spaces)
Launch template | AS_template
VPC | Default VPC
Subnets | Chose four of the available subnets
Load balancing | No load balancer
Additional settings | Enable group metrics collection within CloudWatch
Desired / minimum / maximum | 2 / 2 / 4
Scaling policies initially | None
Create the group, then verify that two EC2 instances launch. The minimum size of 2 means a scale-in policy cannot reduce the group below two instances.
5Create an S3 bucket and upload the scripts Done
Open S3 → Create bucket. Choose a globally unique bucket.
Keep Block all public access enabled.
Upload the two files available on Blackboard: call_S3_10_times_per_min.py and call_S3_1_time_per_min.py.
Copy each object's S3 URI (for example, s3://YOUR-BUCKET/call_S3_10_times_per_min.py).
The scripts should generate approximately ten and one ListBuckets calls per minute, respectively. This API operation lists buckets at the account level; the S3 bucket here is used to distribute the scripts, not as a target for the ListBuckets operation.
6Confirm that the CloudWatch metric exists Done
Open CloudWatch → Metrics → Classic metrics.
Locate the metric that counts S3 ListBuckets API calls.
7Create two CloudWatch alarms Done
In CloudWatch → Alarms → Create alarm, create the two following alarms and use the verified call-count metric that we just checked in point 6:
Setting | High alarm | Low alarm
Metric name | CallCount | CallCount
Resource | ListBuckets | ListBuckets
Statistic | Sum | Sum
Period | 1 minute | 1 minute
Threshold | Greater than 6 | Lower than 2
Datapoints to alarm (under Additional configuration) | 1 out of 1 datapoints (for this demonstration) | 1 out of 1 datapoints (for this demonstration)
Alarm Name | S3CallCount-AlarmHigh-AddCapacity | S3CallCount-AlarmLow-RemoveCapacity
Remove the notification setting.
8Attach simple scaling policies Done
Open EC2 → Auto Scaling Groups, select my-activity-auto-scaling-group, then Automatic scaling.
Create a Dynamic scaling policy (policy type = simple scaling) named S3CallCount-AddCapacity, associate the high alarm, set Add 1 capacity unit and a 120-second cooldown.
Create a second Simple scaling policy named S3CallCount-RemoveCapacity, associate the low alarm, set Remove 1 capacity unit and a 120-second cooldown.
9Run the high-call-rate test Done
Connect by SSH to an instance that has the necessary IAM permissions, internet/network access and Python tools. This can be the original source instance; the Auto Scaling group instances are monitored separately.
Copy both Python files from S3, replacing the placeholders:
Command / script
aws s3 cp s3://YOUR-BUCKET/call_S3_10_times_per_min.py .
aws s3 cp s3://YOUR-BUCKET/call_S3_1_time_per_min.py .
Install Boto3:
Command / script
sudo dnf install -y python3 python3-pip
python3 -m pip install --user boto3
Run the high-call-rate script:
Command / script
python3 call_S3_10_times_per_min.py
Observe CloudWatch → Alarms, Auto Scaling Groups → Activity, and EC2 → Instances. Allow time for metric delivery, alarm evaluation, cooldown and instance launch.
Expected behaviour, if the metric is correctly configured: The high alarm enters ALARM and the Auto Scaling group increases its desired capacity, up to the maximum of 4.
10Run the low-call-rate test Done
Stop the high-call-rate script using Ctrl+C.
Start the low-call-rate script:
Command / script
python3 call_S3_1_time_per_min.py
Observe the low alarm and the Auto Scaling group's activity history. If low call counts are recorded and the alarm/policy is correctly configured, the group should scale in, but never below its minimum of 2 instances.
Reflection: Why might a metric based on S3 API call counts be a poor production scaling signal for a web application? Which alternative metric would better represent actual workload (for example, CPU utilization, request count per target, or queue depth)?
Troubleshooting
Problem | What to check
ALB returns 503 | Registered targets and their health; EC2 security group permits ALB-to-instance HTTP 80.
ALB shows one server only | Both targets are healthy; browser refresh does not guarantee alternating responses.
SSH connection fails | Key-pair format, username ec2-user , inbound TCP 22 from your IP, public IP/network access.
aws s3 cp gives AccessDenied | IAM role permissions for S3 objects and bucket; correct URI and region.
Alarm does not scale instances | Metric datapoints, alarm state, policy association, cooldown, min/max capacity, Auto Scaling activity history.
Final cleanup — required
Do not leave resources running after the practical. Delete the Auto Scaling group before terminating its managed instances, or it may replace them automatically.
Stop the Python test scripts (Ctrl+C). Delete the Auto Scaling group, then verify its managed instances terminate. Terminate the original source instance and both Activity 1 web servers. Delete the launch template and custom AMI. Delete the two CloudWatch alarms and any lab-specific metric/log resources you created. Empty and delete the S3 bucket used for the scripts. Review any other resource you may have created.
Checkboxes are stored locally in this browser where permitted. The HTML file requires no internet connection for its formatting, copy buttons or checklist; AWS console access still requires internet.
```

### Command handouts and script reference

The two Python listings use spaces for indentation.

#### Week 7 · call_S3_10_times_per_min.py

[Original call_S3_10_times_per_min.py](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/call_S3_10_times_per_min.py>)

```python
import boto3
import sched, time

scheduler = sched.scheduler(time.time, time.sleep)

s3 = boto3.client('s3')

while True:
        for i in range(10):
                print('Existing buckets:')
                response = s3.list_buckets()
                for bucket in response['Buckets']:
                        print(bucket['Name'])
                time.sleep(6)
        print('.........................')
```

#### Week 7 · call_S3_1_time_per_min.py

[Original call_S3_1_time_per_min.py](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 7/call_S3_1_time_per_min.py>)

```python
import boto3
import sched, time

scheduler = sched.scheduler(time.time, time.sleep)

s3 = boto3.client('s3')

while True:
        print('Existing buckets:')
        response = s3.list_buckets()
        for bucket in response['Buckets']:
                print(bucket['Name'])
        time.sleep(60)
        print('.........................')
```

#### Week 8 · hadoop-cmds.txt

[Original hadoop-cmds.txt](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 8/hadoop-cmds.txt>)

```text
# DEaS Hadoop Activity - commands to copy
# Run commands line by line unless otherwise indicated

# Create data download directory
mkdir books-input
cd books-input

# Use text editor; e.g. nano to create file: download_books.sh
nano download_books.sh

# Copy/paste following bash script into editor:

#!/bin/bash
for i in {1000..1400}
do
	wget "http://www.gutenberg.org/files/$i/$i.txt"
done

# Save and exit editor; in nano type: CTRL+o : ENTER : CTRL+x

# Make script file executable and run it
chmod +x download_books.sh
./download_books.sh

# Check books have downloaded by checking size of files and directory
cd ..
ls -lh books-input
du -sh books-input

# Use text editor to create mapper script file: mapper.py
nano mapper.py

# Copy/paste following python script into editor:

#!/usr/bin/env python3
import sys
import string
for line in sys.stdin:
    line = line.strip()
    words = line.split()
    for w in words:
        table = w.maketrans('', '', string.punctuation)
        w = w.translate(table).lower()
        print(w, '\t', 1)

# Save and exit editor

# Make script file executable and test it with sample input
chmod +x mapper.py
printf 'I love Hadoop\n Do you love Hadoop?' | ./mapper.py

# In a similar way, add following content to reducer script file: reducer.py

#!/usr/bin/env python3
from collections import defaultdict
import sys
word_count = defaultdict(int)
for line in sys.stdin:
    try:
        line = line.strip()
        word_then_count = line.split()
        word_count[word_then_count[0]] += int(word_then_count[1])
    except:
        continue
for word, count in word_count.items():
    print(word, count)

# Make script file executable and test it with sample output of mapper.py
chmod +x reducer.py
printf 'I love Hadoop\n Do you love Hadoop?' | ./mapper.py | ./reducer.py

# Copy book files to HDFS file system (data is then available to all nodes)
# Create books-input directory then copy files into it and list them
hdfs dfs -mkdir books-input
hdfs dfs -put books-input/**.txt books-input
hdfs dfs -ls books-input

# Locate the Hadoop streaming jar file to run python scripts
find /usr/lib/ -name *hadoop*streaming*.jar

# Run Hadoop on the distributed book data using the mapper & reducer scripts
# Copy/paste the following two lines and run as a single command (in Linux, the
# \ character indicates the second line is still part of the first line)
hadoop jar /usr/lib/hadoop/hadoop-streaming.jar -files mapper.py,reducer.py \
-mapper mapper.py -reducer reducer.py -input books-input -output books-output

# Check there is a books-output directory in HDFS
hdfs dfs -ls

# If hadoop command fails, delete then recreate HDFS books-input directory then
# repeat above two commands
hdfs dfs -rm -R books-input
hdfs dfs -mkdir books-input
hdfs dfs -put books-input/**.txt books-input

# After hadoop command completes, copy books-output directory from HDFS
hdfs dfs -get books-output

# Review the part-0000x output files with less file reader or nano
# [press SPACE to view next page, 'G' to go to end of file,
# 'g' to go to beginning of file, 'q' to quit less]
cd books-output; ls
less part-00000

# Get HDFS to produce a single merged output file on the master node:
cd ..
hdfs dfs -getmerge books-output/part-* ~/books-output.txt
less books-output.txt

# CHALLENGE: You can use S3 with EMR instead of HDFS for input/output.
# [This is important for persistence of data after the cluster is terminated]
# The file pattern: s3://<bucketname>/<keyname> e.g. s3://mybucket/dir/file.txt
# Try to perform the exercise again using S3 as the data source and destination:
# - Copy the books-input folder to a new S3 bucket
# -- (see https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html)
# - Delete all HDFS data using commands given above
# - Run the hadoop command again specifying S3 input and output data directories
# - Ensure books-output files appear on S3
# - Does this operation seem faster or slower than with HDFS?

# DON'T FORGET TO TERMINATE your EMR cluster in your learner lab!
```

#### Week 9 · spark-cmds.txt

[Original spark-cmds.txt](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 9/spark-cmds.txt>)

```text
# DEaS Spark Activity - commands to copy
# Run commands line by line unless otherwise indicated
######################################################

# Start up PySpark shell
pyspark --master yarn --jars /usr/lib/hadoop/hadoop-aws.jar

# Load some data from a public S3 bucket into a Spark dataframe
# These data items are 121 million US airline records from 1987-2008
# for aircraft departing or arriving at airports
# This may take a few minutes to process!
from pyspark.sql import SQLContext
sqlContext = SQLContext(sc)
df = sqlContext.read.format('com.databricks.spark.csv').options(header='true',inferschema='true').load('<your S3 URI for the data>')

# Display the data schema
df.printSchema()

# Define a transformation for the average departure delay grouped by year
from pyspark.sql.types import FloatType
mean_annual_delay = df.withColumn("DepDelay", df["DepDelay"].cast(FloatType())).select(['Year','DepDelay']).groupby('Year').mean()

# Show the top ten records from the transformation (i.e. 10 years)
# This may take a few minutes
mean_annual_delay.show(10)

# Save results to HDFS in CSV format (this will create multiple files)
# This may take a few minutes too
mean_annual_delay.write.save("mean-annual-delay", format="csv")

# Exit the PySpark shell
spark.stop()
exit()

# Get CSV files from HDFS as one merged local file and view
hdfs dfs -ls mean-annual-delay/
hdfs dfs -getmerge mean-annual-delay/part* ~/mean-annual-delay.csv
cd ~
ls
cat mean-annual-delay.csv

##########################
# Spark Challenge Solution
##########################
# The following PySpark commands will create a transformation to provide
# the top 20 average arrival delays, grouped and ordered by month and year:
from pyspark.sql.types import FloatType
mean_arrival_delay = df.withColumn("ArrDelay", df["ArrDelay"].cast(FloatType())).select(['Year','Month','ArrDelay']).groupby('Year','Month').mean().orderBy('Year','Month')
mean_arrival_delay.show(20)

# Note: to order by average delay, use the updated column name "avg(ArrDelay)".
# What is notable about the month/year with the overall highest average arrival delay?
```

#### Week 11 · jupyter_cmds.txt

[Original jupyter_cmds.txt](</Users/tsaperlein/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/2. LSDE/Week 11/jupyter_cmds.txt>)

```text
# DEaS Unit Jupyter Notebook activity - commands and python code for copy/paste
# University of Bristol, UK
#
# Note: all code from Lab 5 in AWS Academy Data Analytics Course
# Refer to the Jupyter Notebook activity PDF for instructions (or Lab 5 in the D.A. course)

###############
## Listing 1 ##
#
# Overview:
# from bokeh.plotting - Calls the plotting command to create the x/y plot.
# output_file ("lines.html") - Creates a file to capture the plot.
# x = [] - Defines data point values.
# p = figure - Creates a new plot with title and access.
# p.line - Creates the line plot.
# show(p) - Displays the plot.
#
## Copy code below this line ##

%pip install bokeh

from bokeh.plotting import figure, output_file, show

# prepare some data
x = [1, 2, 3, 4, 5]
y = [6, 7, 2, 4, 5]

# output to static HTML file
output_file("lines.html")
# create a new plot with a title and axis labels
p = figure(title="simple line example 2", x_axis_label='x', y_axis_label='y')

# add a line renderer with legend and line thickness
p.line(x, y, legend_label="Temp.", line_width=2)

# show the results
show(p)


###############
## Listing 2 ##
#
## Copy code below this line ##

from bokeh.io import show, output_notebook
from bokeh.models import CategoricalColorMapper, ColumnDataSource, FactorRange
from bokeh.plotting import figure, output_file
fruits = ['Apples', 'Pears', 'Nectarines', 'Plums', 'Grapes', 'Strawberries']
counts = [5, 3, 4, 2, 4, 6]

p = figure(x_range=fruits, height=250, toolbar_location=None, title="Fruit Counts")
p.vbar(x=fruits, top=counts, width=0.9)
p.xgrid.grid_line_color = None
p.y_range.start = 0
output_notebook()
show(p)


###############
## Listing 3 ##
#
## Copy code below this line ##

from bokeh.transform import factor_cmap

fruits = ['Apples', 'Pears', 'Nectarines', 'Plums', 'Grapes', 'Strawberries']
years = ['2015', '2016', '2017']

data = {'fruits' : fruits,
          '2015'   : [2, 1, 4, 3, 2, 4],
          '2016'   : [5, 3, 3, 2, 4, 6],
          '2017'   : [3, 2, 4, 4, 5, 3]}

# this creates [ ("Apples", "2015"), ("Apples", "2016"), ("Apples", "2017"), ("Pears", "2015), ... ]
x = [ (fruit, year) for fruit in fruits for year in years ]
counts = sum(zip(data['2015'], data['2016'], data['2017']), ()) # like an hstack

source = ColumnDataSource(data=dict(x=x, counts=counts))

p = figure(x_range=FactorRange(*x), height=250, toolbar_location=None, title="Fruit Counts by Year")
p.vbar(x='x', top='counts', width=0.9, source=source, line_color="white",
         fill_color=factor_cmap('x', palette=["#c9d9d3", "#718dbf", "#e84d60"], factors=years, start=1, end=2))

p.x_range.range_padding = 0.1
p.xgrid.grid_line_color = None
p.y_range.start = 0
p.xaxis.major_label_orientation = 1
output_notebook()
show(p)


#####################
## S3 copy command ##

aws s3 cp s3://aws-tc-largeobjects/CUR-TF-200-ACBDFO-1/Lab5/yellow_tripdata_2017-01.csv  yellow_tripdata_2017-01.csv


###############
## Listing 4 ##
#
# Overview:
# import pandas as pd - Imports the pandas Python library.
# output_file () - Defines the name of the HTML file that stores the visualization produced by the code.
# pd.read_csv () - Creates an instance of the pandas object and reads from the specified comma-separated values (CSV) file.
# df.sample (50) - Reads only 50 lines from the CSV file.
# p.circle - Creates an instance of a circle type plot. The source=source argument sets the the sample ColumnDataSource that was created from the CSV file as the data source for the plot.
# p.title, p.xaxis.axis_label, and p.title.text - Creates the text items in the plot.
# show(p) - Creates the plot that is added to the taxidata.html output file.
#
## Copy code below this line ##

# Summary of taxi trips taken in January 2017
import pandas as pd
from bokeh.plotting import figure, output_file, show
from bokeh.models import ColumnDataSource

output_file('taxidata.html')
df = pd.read_csv('/home/ec2-user/yellow_tripdata_2017-01.csv')
sample = df.sample (50)
source = ColumnDataSource(sample)
p=figure()
p.circle(x='passenger_count', y='total_amount', source=source, size=10, color='green')
p.title.text = 'Taxi rides'
p.xaxis.axis_label = "Passengers"
p.yaxis.axis_label = "Amount paid"
show(p)
```

### Asset inventory

| Supplied material | Coverage |
| --- | --- |
| Weeks 0–5 and 7–11 slides | 11 PDFs, 270 pages, indexed above. Week 6 is Reading Week in the Week 1 schedule. |
| Week 3, 4, 5 and 7 HTML labs | Four handouts with reference text and procedure summaries. |
| Week 1 on-premises vs cloud image | Comparison factors summarized in Week 1. |
| Weeks 4 and 5 Practical Support MOV files | Four distinct silent demos, duplicated across the folders. Reviewed using sampled frames. |
| Week 5 Bristol.txt and AMZN.csv | Text upload fixture and seven-column finance dataset. Indexed by purpose and schema. |
| Week 7 Python scripts | Two ListBuckets workload drivers. |
| Weeks 8, 9 and 11 command handouts | Three handouts with their examples indexed above. |
| Week 9 airline.csv | 6,014,617,642 bytes. Verified file size and header. Use the original for individual records. |
| Week 4, 5 and 7 private-key files | File presence inventoried. Use your own lab key pair. Private-key contents are outside this guide. |

**Week 9 airline.csv header**

```csv
ActualElapsedTime,AirTime,ArrDelay,ArrTime,CRSArrTime,CRSDepTime,CRSElapsedTime,CancellationCode,Cancelled,CarrierDelay,DayOfWeek,DayofMonth,DepDelay,DepTime,Dest,Distance,Diverted,FlightNum,LateAircraftDelay,Month,NASDelay,Origin,SecurityDelay,TailNum,TaxiIn,TaxiOut,UniqueCarrier,WeatherDelay,Year
```
