# Architecture

## SnapChef design

SnapChef is a proposed recipe application that interprets uploaded food photos. The overview shows the main service boundaries in the design.

```mermaid
flowchart LR
    User["Browser or mobile client"]
    Delivery["CloudFront and public content"]
    API["Application Load Balancer and EC2 API"]
    Photos["Private S3 photo storage"]
    Async["EC2 inference workers"]
    State["RDS PostgreSQL metadata and job state"]
    User --> Delivery
    Delivery -->|"Dynamic requests and uploads"| API
    API -->|"Validate and store photo"| Photos
    API -->|"Record processing job"| State
    State -->|"Lease pending jobs"| Async
    Photos -->|"Read photo"| Async
    Async -->|"Result or failure"| State
    API -->|"Read recipe and status"| State
```

Keeping photo bytes in S3 allows the API to handle smaller metadata requests. The proposal distributes EC2 capacity across Availability Zones and uses RDS Multi-AZ for database failover. An asynchronous processing path lets users return to a photo while it is still being analysed. Upload authorisation, access to private objects, retries and a visible failure status belong at those service boundaries. Delivery, access policy and recovery behaviour would need validation before deployment.

## WordFreq measured system

```mermaid
flowchart LR
    Upload["S3 processing bucket"] -->|"Object-created event"| Queue["SQS jobs queue"]
    Queue -->|"Job and object key"| Worker["Go workers on EC2"]
    Upload -->|"Input text"| Worker
    Worker -->|"Persist counts"| Table["DynamoDB results"]
    Worker -->|"Completion notification"| Result["SQS results queue"]
    Queue -->|"Visible backlog"| Alarm["CloudWatch alarms"]
    Alarm -->|"Scale-out or scale-in action"| Group["EC2 Auto Scaling group"]
    Group -->|"Change worker capacity"| Worker
```

Workers fetch the input object, count words and write results. A successful write precedes deletion of the job message. Notification is a separate operation. This ordering matters when interpreting missing notifications and retry behaviour. Completion was therefore measured using persisted result keys, with queue drain and capacity return checked separately.

The proposed WordFreq redesign considered workers across Availability Zones, durable results and triggered scale-out. Any move to zero idle workers requires verifying the first-job signal while capacity is zero, worker startup latency and the treatment of in-flight jobs during scale-in. Those changes were design work outside the six measured runs.
