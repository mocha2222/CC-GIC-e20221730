# Midterm Practical Exam — Variant 9 (Course Enrollments in DynamoDB with an Instance Role)

- **Student name: Soeng prakbormey**
- **Student ID: e20221730**
- **Learner Lab user name: SOENG_PRAKBORMEY**
- **Date completed: 04/12/2026**

## 1. Custom VPC & /26 Subnets
![data-vpc subnets and route table](images/01-data-vpc-subnets.png)

## 2. Table Design
![enrollments keys, on-demand and PITR](images/02-enrollments-table.png)

## 3. Instance Role, No Keys
![LabRole on ddb-client, no stored keys](images/03-instance-role-no-keys.png)

## 4. Batch Data Load
![batch-write-item and 6 items](images/04-batch-write-items.png)

## 5. Access Patterns
![Query by student and by course prefix](images/05-query-by-student.png)
![course-index and query by course](images/06-gsi-query-course.png)

## 6. Safe Writes
![Duplicate refused](images/07-duplicate-refused.png)
![Update and final count](images/08-update-and-count.png)

## 7. README Question
**Why a GSI and not a Scan (1–3 sentences): The base table can only be queried by its partition key (student_id), so "who is enrolled in GIC-CC?" has no key to query on. A Scan with a filter reads every item in the table and only discards non-matches afterward, so with millions of items it is slow and expensive, while a GSI with course_code as its partition key jumps straight to the matching items.**

## Clean-Up Confirmation
- [ ] `ddb-client`, `enrollments`, `cli-sg`, `data-igw`, and `data-vpc` deleted.