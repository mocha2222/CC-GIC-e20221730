# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name: SOENG PRAKBORMEY**
- **Student ID: e20221730**
- **Learner Lab user name: SOENG_PRAKBORMEY**
- **Bucket name: my-bucket-818403919110**
- **Date completed: 11/12/26**

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

-  First, I upload a file to my S3 bucket. S3 detects the new file and sends an event to Lambda. Lambda runs my Python code and moves the file into a folder based on its file type. After that, the function counts the files and prints the results. Finally, CloudWatch saves the output in its logs.

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

- The trigger was limited to PUT events because we only want the function to run when a new file is uploaded. If we select All object create events, copying a file could also trigger the function again. This may cause the function to run repeatedly and create errors.

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

- The LabRole needs permission to access and manage objects in S3, such as copying, deleting, and listing files. It also needs permission to create CloudWatch log groups and write logs.

4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

- AWS Lambda runs my code automatically when an event happens. I don't need to manage any server. I only pay for the compute time and requests used by the function.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [ ] Lambda function deleted.
- [ ] S3 bucket emptied and deleted.