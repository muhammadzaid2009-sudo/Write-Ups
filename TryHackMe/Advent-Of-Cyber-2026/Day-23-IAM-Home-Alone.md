# IAM Home Alone | AoC 2026 | Day 23 | TryHackMe

<img width="1920" height="767" alt="image" src="https://github.com/user-attachments/assets/dea9f302-cbbf-4385-9acc-c24b21a3e695" />

🔗 **Room:** https://tryhackme.com/room/awssecurity-aoc2026-qajqc5u42z

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 23 |
| **Environment** | AWS Console (`us-east-1`) |
| **Skills** | [IAM](https://aws.amazon.com/iam/) enumeration, [role assumption](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) (`sts:AssumeRole`), [S3](https://aws.amazon.com/s3/) object access, [Lambda](https://aws.amazon.com/lambda/) console testing |

---

## 📑 Table of Contents

1. [Task 1 | Introduction](#task-1--introduction)
2. [Task 2 | Enumeration](#task-2--enumeration)
3. [Task 3 | Finding a Way](#task-3--finding-a-way)
4. [Task 4 | Escalation](#task-4--escalation)
5. [Task 5 | Unlock](#task-5--unlock)
6. [Quick Reference](#-quick-reference)
7. [References](#-references)

---

## Task 1 | Introduction

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/5883bb2f-4407-4eb8-b863-09ce78d6b126" />

> *"We finally know where he's hiding,"* Echo says, looking at the screen. *"The Power Plant. That's his base of operations."*
>
> *"Great, let's go!"* McSkidy adds.
>
> *"Not so fast,"* says Echo, frowning at the screen. *"The systems are in lockdown, and the controls are in a cloud account. It looks like Techo locked us out."*
>
> *"Of course he did. But..."* says McSkidy, tapping her chin. *"...I think I have an old temp account somewhere. Maybe that could help."*

### 🎯 Learning Objectives

- Enumerate [IAM](https://aws.amazon.com/iam/) users, policies, and roles from the AWS Console
- Understand what IAM **role assumption** ("Switch Role") does and perform it
- Read objects out of an [S3](https://aws.amazon.com/s3/) bucket
- Use the [Lambda](https://aws.amazon.com/lambda/) console Test feature to run a function

### 🖥️ Connecting to the Machine

Before moving forward, review the questions in the connection card shown below:

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/247361bc-e247-4abf-8f3e-b43ae8d2edf1" />

> [!NOTE]
> To start the AWS environment, click the **Cloud Details** button at the top of the room, then click **Generate Environment**. When the environment is ready, use the **Credentials** tab to navigate to the AWS Console and log in. Ensure you are in the **`us-east-1`** region.

Navigate to the AWS Console login form using the link in the **Credentials** tab and fill in the form with the credentials.

<img width="357" height="508" alt="image" src="https://github.com/user-attachments/assets/4606ba0a-e67c-480f-8364-c7d218cbd986" />

> [!TIP]
> It is normal to see a toast message when the AWS infrastructure is under heavy load. Try pressing the **Generate** button again in 3–5 minutes.

---

## Task 2 | Enumeration

> *"I am logged in!"* McSkidy says. *"Most likely, Techo ignored it as a service account. Now what?"*
>
> *"Now we go on the offense,"* says Echo, smiling. *"Before you touch anything, look around. Let's see what we can do and what we can leverage."*

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/34ba7adf-b32e-4f59-b49b-f84b58b75caf" />

### 🔍 Looking Around

In the AWS Console, search for **IAM** and open the service.

<img width="926" height="262" alt="image" src="https://github.com/user-attachments/assets/dea204e2-85d5-47c1-8105-84734853a556" />

Click **IAM users** in the left-hand menu.

<img width="587" height="349" alt="image" src="https://github.com/user-attachments/assets/0f00d434-eb66-4247-8be6-a55e511fc091" />

> [!NOTE]
> **Theory:** an [IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html) is an identity in an AWS account, something a real person can sign in as. Every user can have permissions attached directly or through a group.

> *"Huh, that's my account, yours, and his. Our accounts have no policy attached and no group assigned. Locked out indeed,"* says McSkidy, pointing at the screen.

### 🔑 Temporary Permissions

> *"Let us start from your temp account and see what we can work with,"* says Echo.

In the users list, click the entry matching the provided user. Open the **Permissions** tab, then expand the attached lab policy. Look for the **`sts:AssumeRole`** entry and note down the role name.

<img width="857" height="693" alt="image" src="https://github.com/user-attachments/assets/32b26cda-0fa1-4525-b8cc-f6e00ba449e8" />

> *"There,"* says Echo. *"One real permission we might use: `sts:AssumeRole` and it is scoped to one role."*

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | How many IAM users are there in total in this account? | `6` |

**📸 Screenshot:**

<img width="1911" height="893" alt="image" src="https://github.com/user-attachments/assets/237ad9ba-b55c-4993-995e-79c3d882f0e0" />

---

## Task 3 | Finding a Way

> *"The policy states that I can assume some role. What actually is a role in this case?"* McSkidy wonders.
>
> *"Different kind of identity,"* Echo says. *"You do not log in directly, you become it, temporarily, if something already trusts you to."*

> [!NOTE]
> **Theory:** a [role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) is an identity with its own permissions, but no password or login of its own. Instead, its **trust policy** lists exactly who is allowed to "become" it: a user, another role, or an AWS service. That's the key difference from a user: a role always has to be handed to you by something that trusts you.

### 🔎 Tracking Down the Role

In the IAM Console, click **Roles** in the left-hand menu, and search for a role name that matches the role in the policy.

<img width="578" height="299" alt="image" src="https://github.com/user-attachments/assets/63df7a56-e016-4186-9e77-f3bfca14b9af" />

Click the role. Then, in the **Permissions** tab, expand the attached policy.

<img width="814" height="674" alt="image" src="https://github.com/user-attachments/assets/f09c9faa-1206-4dcf-8c33-bd87ff14bb02" />

Navigate to the **Trust relationships** tab and look at the trusted entities. This should match your temporary user.

<img width="693" height="348" alt="image" src="https://github.com/user-attachments/assets/0d122c19-efee-4565-a358-559ef7fb1eb3" />

> *"There you go!"* Echo says. *"You have permission to read a specific bucket and the appropriate trust."*

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What is the name of the first role you found? | `PowerPlantAuditRole` |

---

## Task 4 | Escalation

> *"Alright,"* says Echo. *"Time to actually become it. Or better said, time to switch roles."*

> [!NOTE]
> **Theory:** [Switch Role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-console.html) (the console version of `sts:AssumeRole`) temporarily swaps your active permissions for a role's, without logging out. Everything you do next happens as the role instead, until you switch back or the session expires.

### 🎭 Becoming the Auditor

Click the account menu in the top-right corner of the console, then **Switch Role**.

> [!TIP]
> If multi-session is turned on, you can first click **Turn off multi-session support** and log in again with the provided credentials.

<img width="306" height="612" alt="image" src="https://github.com/user-attachments/assets/45321fd6-1409-4450-a916-26525eacd19a" />

Fill in your own account ID and the role name you found, and confirm. Optionally, you can also customize the displayed name and color.

<img width="821" height="569" alt="image" src="https://github.com/user-attachments/assets/c53fe917-c353-4a51-8908-94b137b26193" />

> *"You're in. Now look for anything useful with your newfound role. Remember that you have S3 permissions now, so better start from there."*

### 🗄️ Into the Vault

Search for **S3** and open the service.

<img width="554" height="177" alt="image" src="https://github.com/user-attachments/assets/418e16bc-1ebd-4b76-9fed-906b8c5e6339" />

There is one bucket in the account. Click on it.

<img width="659" height="300" alt="image" src="https://github.com/user-attachments/assets/851a48e4-9e2d-4bbf-99eb-3397c41b0aed" />

> [!NOTE]
> **Theory:** the [S3](https://aws.amazon.com/s3/) service stores files as **objects** inside **buckets**. If a role's permissions allow it, you can open a bucket in the console the same way you'd browse a folder, and download or preview any object inside it.

Ensure you open and note down the value from `password.txt`, as you will need it later.

<img width="1267" height="206" alt="image" src="https://github.com/user-attachments/assets/796859e0-9744-4bfd-98ac-741655cfbb5b" />

> *"Notes, status log, access code..."* McSkidy reads them over. *"And also this ops-access one: Ops role for Power Plant systems."*
>
> *"That sounds interesting, let's have a look."*

Open the `ops-access.txt` file in the bucket, and note down the role name. Navigate back to the IAM service and **Roles**.

<img width="578" height="299" alt="image" src="https://github.com/user-attachments/assets/3629e32c-70c4-40c7-833c-da381d81187e" />

Look at the permissions for the second role, like you did before.

<img width="827" height="663" alt="image" src="https://github.com/user-attachments/assets/e42eae0f-66b9-4d3b-a674-460a1da987f0" />

> *"Yes, this helps us move forward, you can actually run a Lambda function,"* adds Echo.

### 🔁 Becoming Ops

Switch role again, this time using the new role name from the S3 file.

<img width="814" height="572" alt="image" src="https://github.com/user-attachments/assets/b9ffdf0e-7a8c-4cbc-b16c-8d7a6915191a" />

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What is the access code you found inside the vault? | `TechoWasHere99` |
| 2 | What is the name of the second role, the one found in the vault file? | `PowerPlantOpsRole` |

---

## Task 5 | Unlock

> *"Ha-HA, ops role can actually do something. And we found a password to work with,"* exclaims Echo.

### ⚙️ Find the Control Function

Search for **Lambda** and open the service.

<img width="611" height="256" alt="image" src="https://github.com/user-attachments/assets/6171c532-e816-44b4-8dbe-c64540cc8c6e" />

Click on the **PowerPlantUnlock** function, then click the **Test** button and create a new test event.

<img width="1132" height="607" alt="image" src="https://github.com/user-attachments/assets/3a4f2c0a-1379-4139-940f-1cc47cec5adf" />

> [!NOTE]
> **Theory:** [AWS Lambda](https://aws.amazon.com/lambda/) runs a small piece of code on demand, without you managing a server. The console's **Test** form lets you run that code directly, feeding it whatever input you want and watching what it returns.

> *"Let's just try and run it, see what happens,"* says McSkidy.

In the test event window, insert a name for the event, clear the values between the curly brackets, click **Save**, and then click **Invoke**.

<img width="628" height="690" alt="image" src="https://github.com/user-attachments/assets/0fbcd040-725e-4719-9d6e-e30852f641f9" />

```json
{
  "status": "ACCESS DENIED",
  "message": "Invalid or missing access code. PowerPlant systems remain locked.",
  "components": [
    "[ ] Reactor Core - LOCKED",
    "[ ] Cooling System - LOCKED",
    "[ ] Turbine Control - LOCKED",
    "[ ] Main Gate - LOCKED",
    "[ ] Security Doors - LOCKED"
  ]
}
```

> *"Try the password we just found,"* confirms Echo.

### 🔓 Unlocking the Plant

Change the test event to include the access code you found. The input should look like the snippet below, replacing the redacted part. Then invoke the function again with the new input.

```json
{
  "password": "[REDACTED]"
}
```

They hear a rumbling coming from the Power Plant. Something is happening.

```json
{
  "status": "ACCESS GRANTED",
  "components": [
    "Reactor Core - UNLOCKED",
    "Cooling System - UNLOCKED",
    "Turbine Control - UNLOCKED",
    "Main Gate - UNLOCKED",
    "Security Doors - UNLOCKED"
  ],
  "flag": "[REDACTED]"
}
```

> *"That's it. We did it,"* McSkidy breathes. *"We have unlocked everything."*

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What is the flag returned once the Power Plant is unlocked? | `THM{th3_f1n4l_sh0wd0wn}` |

### 🧾 All Answers at a Glance

| # | Task | Question | Answer |
| :-: | :--- | :--- | :--- |
| 1 | Task 2 | How many IAM users are there in total in this account? | `6` |
| 2 | Task 3 | What is the name of the first role you found? | `PowerPlantAuditRole` |
| 3 | Task 4 | What is the access code you found inside the vault? | `TechoWasHere99` |
| 4 | Task 4 | What is the name of the second role, found in the vault file? | `PowerPlantOpsRole` |
| 5 | Task 5 | What is the flag returned once the Power Plant is unlocked? | `THM{th3_f1n4l_sh0wd0wn}` |

---

## 🔖 Quick Reference

### 🧠 Identity Chain

```
Temp IAM user (no direct permissions)
    -> sts:AssumeRole -> PowerPlantAuditRole (S3 read access)
        -> read password.txt, ops-access.txt in the S3 bucket
    -> sts:AssumeRole -> PowerPlantOpsRole (Lambda access)
        -> invoke PowerPlantUnlock with the access code
```

### 🗝️ Credentials Collected

| Item | Value |
| :-: | :--- |
| Access code (`password.txt`) | `TechoWasHere99` |
| First role (from the user's policy) | `PowerPlantAuditRole` |
| Second role (from `ops-access.txt`) | `PowerPlantOpsRole` |
| Lambda function | `PowerPlantUnlock` |

### ⌨️ Console Actions

| Goal | Where / How |
| :--- | :--- |
| List IAM users | IAM → **Users** |
| Check a user's attached permissions | IAM → Users → select user → **Permissions** tab |
| Find a role's permissions | IAM → **Roles** → select role → **Permissions** tab |
| Find who can assume a role | IAM → Roles → select role → **Trust relationships** tab |
| Assume (switch into) a role | Account menu (top-right) → **Switch Role** → account ID + role name |
| Browse a bucket's objects | S3 → select bucket → click a file to preview/download |
| Run a Lambda function with custom input | Lambda → select function → **Test** → create/edit test event → **Invoke** |

---

## 📚 References

### 🔧 AWS Services

| Service | Link |
| :--- | :--- |
| IAM (Identity and Access Management) | [aws.amazon.com/iam](https://aws.amazon.com/iam/) |
| IAM Users | [AWS Docs](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html) |
| IAM Roles | [AWS Docs](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) |
| Switching to a role (console) | [AWS Docs](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-console.html) |
| STS `AssumeRole` API | [AWS Docs](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) |
| S3 (Simple Storage Service) | [aws.amazon.com/s3](https://aws.amazon.com/s3/) |
| AWS Lambda | [aws.amazon.com/lambda](https://aws.amazon.com/lambda/) |
| Testing Lambda functions in the console | [AWS Docs](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html) |

### 🧠 Concepts

| Topic | Link |
| :--- | :--- |
| MITRE ATT&CK: Valid Accounts (Cloud Accounts) (T1078.004) | [attack.mitre.org](https://attack.mitre.org/techniques/T1078/004/) |
| Principle of least privilege | [Wikipedia](https://en.wikipedia.org/wiki/Principle_of_least_privilege) |
