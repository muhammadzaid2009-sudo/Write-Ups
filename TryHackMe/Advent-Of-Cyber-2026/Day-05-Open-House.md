<div align="center">

# 🔎 Open House | AoC 2026 | TryHackMe

**OSINT Write-Up: How a Town Handed Attackers Everything They Needed**

![Platform](https://img.shields.io/badge/Platform-TryHackMe-212C42?style=for-the-badge&logo=tryhackme&logoColor=white)
![Event](https://img.shields.io/badge/Event-Advent%20of%20Cyber%202026-C11111?style=for-the-badge)
![Category](https://img.shields.io/badge/Category-OSINT-1F6FEB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-2EA043?style=for-the-badge)

<img width="1920" height="648" alt="Open House room banner" src="https://github.com/user-attachments/assets/169a62d5-9859-40aa-858f-8505b11be746" />

🔗 **Room:** [tryhackme.com/room/osint-aoc2026-ux3m6ejgdy](https://tryhackme.com/room/osint-aoc2026-ux3m6ejgdy)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Task 1: Everybody Got the Same Email](#-task-1--everybody-got-the-same-email)
- [Task 2: Lookin' Up Wareville](#-task-2--lookin-up-wareville)
  - [Step 1: The Town Notice Board](#step-1--the-town-notice-board)
  - [Step 2: The Page Nobody Linked To](#step-2--the-page-nobody-linked-to)
  - [Step 3: The Report That Talks Too Much](#step-3--the-report-that-talks-too-much)
  - [Step 4: One Name, Everywhere](#step-4--one-name-everywhere)
- [Questions & Answers](#-questions--answers)
- [Attack Chain Summary](#-attack-chain-summary)
- [Key Takeaways](#-key-takeaways)
- [Defensive Recommendations](#%EF%B8%8F-defensive-recommendations)

---

## 📌 Overview

| | |
|---|---|
| **Room** | Open House |
| **Event** | Advent of Cyber (AoC) 2026 |
| **Platform** | TryHackMe |
| **Topic** | Open Source Intelligence (OSINT) |
| **Scenario** | A phishing campaign hit every resident of Wareville, and every email was personalised. |
| **Tools Used** | Firefox, `exiftool`, the AttackBox |

### 🎯 Learning Objectives

- Understand what OSINT is and why attackers start there
- Find pages a website did not intend you to visit
- Read the hidden details stored inside a file
- Follow a username to the person behind it

---

## 📬 Task 1 | Everybody Got the Same Email

<img width="960" height="150" alt="Task 1 banner" src="https://github.com/user-attachments/assets/2b5246eb-f34f-479c-99ed-9276d385c18f" />

### 📖 Scenario

Something about the phishing email has been bothering McSkidy all morning. It was not a generic scam. Every person in Wareville received one, and **every single one was different**:

- The baker's email mentioned her bakery by name.
- The harbourmaster's email knew which boat he owned.
- The whole town clicked because each email read like it was written by someone who actually knew them.

Nobody broke into anything to learn all of that. McSkidy suspects the town simply **handed the information over, one page and one post at a time**, and nobody noticed. To find out, she opens a browser and starts looking at Wareville the way an attacker would.

### 🔌 Connecting to the Machine

Before moving forward, review the questions on the connection card below:

<div align="center">
<img width="600" height="400" alt="Connection card" src="https://github.com/user-attachments/assets/474a4ab8-46f4-49a3-8d11-1ff723ce4575" />
</div>

---

## 🕵️ Task 2 | Lookin' Up Wareville

### Nothing Was Stolen

> *"Right. If I were them, where would I start?"*

The answer is not hacking. That comes later, and often it never comes at all. An attacker's first move is usually to **sit and read**, because an astonishing amount of information about people and organisations sits in plain sight, free to anyone who looks.

> [!NOTE]
> **Theory: What is OSINT?**
> `OSINT` stands for **Open Source Intelligence**. "Open source" here has nothing to do with software. It simply means the information is out in the open and free for anyone to access.
> Reading someone's public profile is OSINT. Looking up a company's staff page is OSINT. There is no hacking, no passwords, and no laws broken. That is exactly what makes it so useful to attackers and so hard to spot: **the target never knows you were looking.**

McSkidy's conclusion: the attackers did not steal anything to write those emails. They did their homework. She starts where anyone would, with the town's own newspaper.

---

### Step 1 | The Town Notice Board

Open Firefox on the AttackBox and browse to:

```
http://<MACHINE-IP>
```

This is the public website of the **Wareville Gazette**, and it looks like every small-town newspaper site you have ever seen.

<div align="center">
<img width="1075" height="768" alt="Wareville Gazette homepage" src="https://github.com/user-attachments/assets/f17a9b65-56fc-4a01-abbd-47480388ff66" />
</div>

Most pages are what you would expect, but the **Our Team** page deserves attention. It lists everyone who works at the paper, along with:

- 👤 Full name
- 💼 Job title
- 📧 Work email address

> *"Names, roles, and the email format all on one page. I could write a convincing email to any one of these people in about thirty seconds."*

A staff page is not a mistake. It is genuinely useful for readers. An attacker, however, reads it as a **shopping list**. Once you know the email format is `firstname.lastname@gazette.thm`, you can reach anyone in the building without ever being told their address.

---

### Step 2 | The Page Nobody Linked To

> *"That's the front door. Now, what did they leave round the back?"*

> [!NOTE]
> **Theory: robots.txt**
> Most websites have a file called `robots.txt` at the root of the site. It is a polite note to search engines such as Google, listing pages the owner would rather not appear in search results.
> 1. It is **public**, and anyone can read it by visiting it.
> 2. *"Please don't index this"* is **not** the same as *"you can't go here."* It asks search engines to look away, and nothing more.

Visit the file directly:

```
http://10.113.133.246/robots.txt
```
<img width="1920" height="807" alt="image" src="https://github.com/user-attachments/assets/fff2d2b2-6fa3-4e05-9bfc-b7a4549a5fae" />


The response is a short plain-text file. Read the line beginning with `Disallow:`. That is a path on the website, and **no link to it exists anywhere on the Gazette's pages**.

Append that path to the base URL in the address bar and press Enter:

```
http://10.113.133.246/archive
```

> *"Well. Hello."*

The page loads perfectly. It was never hidden, only **never linked**, and someone assumed that was enough.

---

### Step 3 | The Report That Talks Too Much

The unlinked page hosts an old **annual report**, free to download. Save it to the machine.

> *"A PDF. People always forget about the PDFs."*

> [!NOTE]
> **Theory: Metadata**
> Every file quietly records information about itself, called **metadata**. A photo remembers the camera, the date, and sometimes the exact GPS location. A document remembers the program that made it and, very often, the **account name of the person who wrote it**.
> None of this shows on screen when you open the file. It is written automatically, and almost nobody publishing a file knows it is there.

Extract the metadata with `exiftool`:

```bash
exiftool Downloads/WarevilleGazetteAnnualReport2025.pdf
```

<div align="center">
<img width="1558" height="635" alt="exiftool output of the annual report" src="https://github.com/user-attachments/assets/52b2dc13-7707-4425-9806-bc9d52f7dbfc" />
</div>

> The output above is trimmed. Run the command yourself and look for the `Author` line.

The `Author` field is not a person's name. It is a **username**, the one the report's writer uses to log in to their computer.

> *"And there it is."*

---

### Step 4 | One Name, Everywhere

A username feels like a small find. It is not.

> [!NOTE]
> **Theory: Username Reuse**
> Hardly anyone invents a fresh username for every site they join. People pick a handle they like and reuse it for years across social media, forums, gaming accounts, and work systems. One username found in one place becomes a **thread you can pull**.
> Tools such as **Sherlock** and **WhatsMyName** automate this by checking a single name against hundreds of sites at once.

Take the username from the report and search for it on the Gazette site. It appears on the unlinked page found earlier, next to a **real name, a job title, and a personal bio** the author wrote about themselves.

<div align="center">
<img width="2480" height="1328" alt="Username found on the Gazette site next to the staff member's profile" src="https://github.com/user-attachments/assets/bd24cfdc-0040-48c6-88e4-495de183b00d" />
</div>

> *"So now I've got a name, a face, a job, an email address, and whatever they felt like sharing in their bio. That's a phishing email. That's exactly how you'd write one that works."*

---

## ✅ Questions & Answers

### Q1 | What is the name of the file that tells search engines which pages to skip?

**Answer:** `robots.txt`

### Q2 | Which username is stored in the report's metadata?

<div align="center">
<img width="1213" height="610" alt="Metadata Author field showing the username" src="https://github.com/user-attachments/assets/fe3bf27f-4888-4bd0-8ca9-ec016e5a9ff1" />
</div>

**Answer:** `jfrostwood`

### Q3 | Which member of Gazette staff does that username belong to?

<div align="center">
<img width="1920" height="839" alt="Gazette staff profile matching the username" src="https://github.com/user-attachments/assets/735ad211-de8a-4f57-aa04-0d4a82033203" />
</div>

**Answer:** `Jamie Frostwood`

| # | Question | Answer |
|:-:|----------|--------|
| 1 | File that tells search engines which pages to skip | `robots.txt` |
| 2 | Username stored in the report's metadata | `jfrostwood` |
| 3 | Staff member who owns that username | `Jamie Frostwood` |

---

## 🧭 Attack Chain Summary

```mermaid
flowchart LR
    A[Public Gazette website] --> B[Our Team page: names, roles, email format]
    B --> C[robots.txt: Disallow path]
    C --> D[Unlinked page with annual report PDF]
    D --> E[exiftool: Author metadata]
    E --> F[Username: jfrostwood]
    F --> G[Gazette search: Jamie Frostwood profile and bio]
    G --> H[Personalised phishing email]
```

| Stage | Technique | Result |
|-------|-----------|--------|
| 1. Recon | Browsing the public site | Staff names, roles, email format |
| 2. Discovery | Reading `robots.txt` | Unlinked page revealed |
| 3. Extraction | `exiftool` on the PDF | Username in the `Author` field |
| 4. Correlation | Searching the username | Real name, job title, personal bio |

---

## 💡 Key Takeaways

- **OSINT needs no exploit.** Everything here was public, legal to read, and invisible to the target.
- **`robots.txt` is not access control.** It is a public signpost that can point attackers straight to what you wanted hidden.
- **Unlinked does not mean private.** A page nobody links to is still reachable by anyone who knows the path.
- **Files leak metadata.** Documents can expose usernames, software versions, and more without the author knowing.
- **Reused usernames connect identities.** One handle can link work accounts, social profiles, and personal details.
- **Small details add up.** A name, a role, an email format, and a bio are enough for a convincing phishing email.

---

## 🛡️ Defensive Recommendations

| Risk | Mitigation |
|------|-----------|
| Staff pages expose names and email formats | Limit published detail and use role-based contact addresses where possible |
| Sensitive paths listed in `robots.txt` | Protect them with authentication, not obscurity |
| Unlinked pages with sensitive content | Enforce proper access controls instead of relying on being unlisted |
| Metadata in published files | Strip metadata (e.g. with `exiftool -all=`) before publishing documents |
| Reused usernames | Use distinct handles for work and personal accounts |
| Personalised phishing | Run awareness training and use email filtering and verification procedures |

---

<div align="center">

*Written as part of TryHackMe's Advent of Cyber 2026.*
*Happy hunting! 🎄*

</div>
