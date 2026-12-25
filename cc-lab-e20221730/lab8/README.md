# Cloud Lab 8 — Cost Estimation

- **Student name:** Soeng Prakbormey
- **Student ID:** e20221730
- **Date completed:** 25 December 2026
- **Region:** US West (Oregon)
- **Public estimate:** [Open the saved AWS estimate](https://calculator.aws/#/estimate?utm_source=chatgpt.com&id=97700cf764ccbe4e2ee09fd9b586c9d6934dd299)
- **CSV export:** [estimate.csv](estimate.csv)

[Cost summary](#4-cost-summary) · [Questions and answers](#questions-and-answers)

## 1. Services added

![AWS estimate listing Elastic Load Balancing, Amazon EC2 and Amazon RDS for MySQL](images/01-services-added.png)

## 2. Load balancer configuration

![One Application Load Balancer selected in US West (Oregon)](images/02-load-balancer.png)

## 3. EC2 configuration

![On-Demand Linux t4g.nano instance with 30 GB of gp3 EBS storage](images/03-ec2.png)

## 4. Cost summary

The estimate has **$0.00 in upfront costs**.

| Service | Monthly cost (USD) | 12-month cost (USD) |
|:---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 23.30 | 279.55 |
| Amazon RDS for MySQL | 285.07 | 3,420.84 |
| **AWS total** | **359.84** | **4,318.08** |

The annual service costs add up to $4,318.03. The AWS total is five cents higher because it uses the rounded monthly total ($359.84 × 12). The CSV lists EC2 at $23.295625 per month before rounding.

![AWS summary showing $359.84 per month and $4,318.08 for 12 months](images/04-summary.png)

## 5. CSV export

[View the full cost breakdown and service configurations](estimate.csv)

![Exported estimate open in Excel with the summary and three service rows](images/05-csv-export.png)

## 6. Shared link

![AWS confirmation that the estimate was saved with a public share link](images/06-share-link.png)

## Questions and answers

### 1. Which service costs the most, and why?

**Amazon RDS for MySQL costs $285.07 per month**, about 79% of the total. The database runs a `db.m6g.large` instance all month. The Multi-AZ deployment also maintains a standby in another Availability Zone, which adds compute and storage costs.

### 2. How would switching RDS from Multi-AZ to Single-AZ affect cost and availability?

With the same instance type and 100 GB of gp2 storage, I would expect the monthly RDS cost to drop by roughly half, from **$285.07 to about $143**. This is an approximation based on removing the standby. The saved estimate uses Multi-AZ.

Single-AZ loses [automatic failover to a standby in another Availability Zone](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html). If the primary instance or its zone fails, the application may be unable to reach the database for longer while it recovers.

### 3. Why is daily spike traffic cheaper than running two EC2 instances all the time?

One instance runs continuously. The second runs for 8 hours and 30 minutes each weekday, or **42.5 hours per week**. Running it continuously would take 168 hours per week. With On-Demand pricing, the schedule saves **125.5 instance-hours per week** in compute charges.

### 4. Why estimate costs before deploying an architecture?

An estimate helps check whether the design fits the budget and shows which choices have the biggest effect on the bill. In this lab, RDS alone costs more than EC2 and the load balancer combined. Knowing that before deployment helps the team decide whether the shorter recovery time of Multi-AZ is worth the extra cost.

