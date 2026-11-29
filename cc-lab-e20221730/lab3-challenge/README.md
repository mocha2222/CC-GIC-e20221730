# Cloud Lab 3 Challenge Submission — Secure S3 Bucket

Copy this template to `cc-lab-YOUR_ID/lab3-challenge/README.md` in your own repository. Follow [the challenge](lab3-challenge.md). Put your screenshots in `lab3-challenge/images/` and your policy in `lab3-challenge/bucket-policy.json`.

- **Student name:** Soeng Prakbormey
- **Student ID:** e20221730
- **Learner Lab user name:** SOENG_PRAKBORMEY
- **Bucket name:** clab-datastore-818403919110
- **Date completed:** 2026-11-29

---

## 1. Bucket

![Bucket list](images/01-bucket.png)

## 2. Object ownership

![Object Ownership](images/02-object-ownership.png)

## 3. Public access policy

![Bucket policy](images/03a-bucket-policy.png)

![Public object loaded in the browser](images/03b-public-object.png)

![Private object denied](images/03c-private-object.png)

My policy is in [bucket-policy.json](bucket-policy.json).

The `Resource` line in the policy limits public access to the `public/` folder:

```json
"Resource": "arn:aws:s3:::clab-datastore-818403919110/public/*"
```

The `/*` after `public/` matches every object inside the `public/` folder. It does not match objects in other folders or objects at the root of the bucket.

## 4. Versioning

![Versioning enabled](images/04-versioning.png)

## 5. Lifecycle rule

![Lifecycle rule](images/05-lifecycle.png)

---

## Questions

1. You turned off parts of **Block Public Access** for this bucket. Why was that needed, and why is it still safe for the objects outside `public/`?
2. What is a **noncurrent version**? Give an example from your own test.
3. Why move noncurrent versions to S3 Standard-IA instead of deleting them?

### 1. Why did we turn off parts of Block Public Access?

Amazon S3 blocks public access settings stop a bucket or its objects from being public. We needed to turn off the two settings that block public bucket policies and public object access. Otherwise, AWS would reject or ignore the bucket policy that allows public reading.

It is still safe for objects outside `public/` because the bucket policy is limited by its `Resource` value:

```text
arn:aws:s3:::clab-datastore-818403919110/public/*
```

This policy only gives public `GetObject` permission to objects in `public/`. Objects in private folders or at the bucket root do not match this resource. They keep the normal private permissions. The private-object browser test showed an `AccessDenied` result.

### 2. What is a noncurrent version?

An object version is noncurrent when it is no longer the latest version of that object. This happens after versioning is enabled and the same object key is uploaded again.

For example, if `public/example.txt` first contained `Version 1`, then it was uploaded again with `Version 2`, `Version 1` became a noncurrent version. `Version 2` is the current version. The old `Version 1` is not deleted and can be downloaded or restored if its version ID is known.

### 3. Why move noncurrent versions to S3 Standard-IA?

We move noncurrent versions to S3 Standard-Infrequent Access (Standard-IA) because old versions may still be needed for recovery, checking, or restoring data, but they are accessed much less often than the latest version.

Standard-IA usually costs less for stored data than S3 Standard. This saves money while keeping old versions available. We should not delete them immediately because deleting a noncurrent version removes that saved copy permanently. The lifecycle rule also uses a storage transition, not deletion, for the noncurrent versions.

## AI note (optional)

No AI tool was used for the main configuration or answers. I checked the configuration by viewing the bucket policy, opening the public object in a browser, trying to open the private object, and viewing the versioning and lifecycle settings in the AWS console.

## Clean up

- [ ] All object versions deleted and the bucket deleted.