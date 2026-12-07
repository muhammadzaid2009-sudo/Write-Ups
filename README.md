<!--
  Write-Ups | Muhammad Zaid
  A collection of notes and walkthroughs from authorized cybersecurity labs.
-->

<div align="center">

<br>

# `>_ Write-Ups`

**CTFs · Security Labs · Technical Notes**

<sub>A practical learning journal that documents the process, not just the flag.</sub>

<br>

<a href="./TryHackMe/"><img src="https://img.shields.io/badge/Platform-TryHackMe-C11111?style=for-the-badge&logo=tryhackme&logoColor=white" alt="TryHackMe"></a>
<a href="https://muhammad-zaid.gitbook.io/muhammad-zaid-ctf-docs/"><img src="https://img.shields.io/badge/GitBook-Read%20online-3884FF?style=for-the-badge&logo=gitbook&logoColor=white" alt="GitBook"></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-238636?style=for-the-badge" alt="MIT License"></a>

<br><br>

<img src="https://img.shields.io/github/directory-file-count/muhammadzaid2009-sudo/Write-Ups/TryHackMe?type=file&extension=md&style=flat-square&label=Write-ups&color=0d1117&labelColor=30363d" alt="Write-up count">
<img src="https://img.shields.io/github/last-commit/muhammadzaid2009-sudo/Write-Ups?style=flat-square&label=Last%20update&color=0d1117&labelColor=30363d" alt="Last update">
<img src="https://img.shields.io/github/stars/muhammadzaid2009-sudo/Write-Ups?style=flat-square&color=0d1117&labelColor=30363d" alt="Stars">

<br><br>

[**Browse write-ups**](#-write-ups) &nbsp;·&nbsp; [**Method**](#-how-i-write-them) &nbsp;·&nbsp; [**Roadmap**](#-roadmap) &nbsp;·&nbsp; [**Connect**](#-connect)

</div>

<br>

## 📖 About

This is my collection of **CTF walkthroughs and cybersecurity lab notes**. I use it to document what I learn while practising enumeration, web security, Linux, privilege escalation, and other security concepts in authorized environments.

Every write-up aims to be useful beyond the final result: explain the approach, record important findings, and capture the lessons worth remembering.

<br>

## 🗂️ Write-ups

<!-- WRITEUPS_START -->

### 🟠 TryHackMe

| Write-up |
|---|
| [Day 02 Key Under the Mat](<./TryHackMe/Advent-Of-Cyber-2026/Day-02-Key Under the Mat.md>) |
| [Day 03 Gone Phishing](<./TryHackMe/Advent-Of-Cyber-2026/Day-03-Gone-Phishing.md>) |
| [Day 04 Home Alone](<./TryHackMe/Advent-Of-Cyber-2026/Day-04-Home-Alone.md>) |
| [Day 05 Open House](<./TryHackMe/Advent-Of-Cyber-2026/Day-05-Open-House.md>) |
| [Day 06 hLLM Alone](<./TryHackMe/Advent-Of-Cyber-2026/Day-06-hLLM-Alone.md>) |
| [Agent T](<./TryHackMe/Agent-T.md>) |
| [Hammer CTF](<./TryHackMe/Hammer-CTF.md>) |
| [Operation Promotion](<./TryHackMe/Operation-Promotion.md>) |
| [Recruite CTF](<./TryHackMe/Recruite-CTF.md>) |
| [Relevant CTF WriteUp](<./TryHackMe/Relevant-CTF-WriteUp.md>) |
| [RootMe CTF WriteUp](<./TryHackMe/RootMe-CTF-WriteUp.md>) |
| [Silent Monitor CTF](<./TryHackMe/Silent-Monitor-CTF.md>) |
| [Simple CTF](<./TryHackMe/Simple-CTF.md>) |
| [Support CTF](<./TryHackMe/Support-CTF.md>) |
| [ToolsRus CTF](<./TryHackMe/ToolsRus-CTF.md>) |

### 🔴 HackTheBox

| Write-up |
|---|
| [Spindle](<./HackTheBox/Spindle.md>) |

### 🟡 PortSwigger

| Write-up |
|---|
| [Unprotected admin functionality](<./PortSwigger/Broken-Access-Control/Unprotected admin functionality.md>) |
| [Information disclosure in error messages](<./PortSwigger/Information-Disclosure/Information disclosure in error messages.md>) |
| [SQL injection vulnerability in WHERE clause allowing retrieval of hidden data](<./PortSwigger/SQL Injection/SQL injection vulnerability in WHERE clause allowing retrieval of hidden data.md>) |

<!-- WRITEUPS_END -->

> New walkthroughs are added as I complete and document more labs.

<br>

## 🧭 How I write them

Each write-up follows the same path, so they are easy to scan and compare.

```mermaid
flowchart LR
    A["🔍 Recon<br/>Scope & services"] --> B["🧪 Enumeration<br/>Dig into what's exposed"]
    B --> C["💥 Exploitation<br/>Foothold"]
    C --> D["⬆️ Privilege escalation<br/>Root / admin"]
    D --> E["📝 Lessons<br/>What I'd do differently"]
```

**Inside every write-up**

| Section | What it contains |
| :-- | :-- |
| **Overview** | The room or machine, difficulty, and the goal. |
| **Methodology** | The steps I took and *why* I took them. |
| **Key findings** | The vulnerabilities or misconfigurations that mattered. |
| **Lessons learned** | Mistakes, dead ends, and what to check first next time. |
| **References** | Docs and resources for going deeper. |

<br>

## 🎯 What you'll find

| Focus area | What I document |
| :-- | :-- |
| 🔎 **Reconnaissance** | Enumeration methodology and service discovery |
| 🌐 **Web security** | Common web vulnerabilities and testing observations |
| 🐧 **Linux security** | System exploration and privilege-escalation concepts |
| 🪟 **Windows & AD** | Windows environments and directory-service fundamentals |
| 🧩 **Problem solving** | Tool usage, troubleshooting, and lessons learned |

<br>

## 📚 How to use this repo

1. Open a challenge from the list above.
2. Follow the methodology and technical notes.
3. Review the key findings and lessons learned.
4. Use the references to explore the concepts further.

> [!NOTE]
> Write-ups are learning notes. Challenge environments, tools, and exact steps can change, so always validate details in your own authorized lab.

<br>

## 🗺️ Roadmap

- [x] Build a foundation through TryHackMe rooms and guided labs
- [ ] Continue practising web security with PortSwigger Web Security Academy
- [ ] Expand hands-on practice with Hack The Box
- [ ] Document more Windows and Active Directory labs
- [ ] Build and test a personal lab environment
- [ ] Add more focused notes on detection, investigation, and remediation

<br>

## ⚠️ Disclaimer

> [!WARNING]
> All material here is shared for **educational purposes** and is based on CTFs, intentionally vulnerable systems, and environments where testing is authorized.
>
> Only test systems that you own or have explicit permission to assess. Do not use these notes to access or disrupt systems without authorization.

<br>

## 🤝 Connect

<div align="center">

<a href="https://www.linkedin.com/in/muhammad-zaid2009/"><img src="https://img.shields.io/badge/LinkedIn-Muhammad%20Zaid-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="https://tryhackme.com/p/muhammadzaid2009"><img src="https://img.shields.io/badge/TryHackMe-muhammadzaid2009-212C42?style=for-the-badge&logo=tryhackme&logoColor=white" alt="TryHackMe"></a>
<a href="https://github.com/muhammadzaid2009-sudo"><img src="https://img.shields.io/badge/GitHub-muhammadzaid2009--sudo-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
<a href="https://medium.com/@muhammadzaid2009"><img src="https://img.shields.io/badge/Medium-Articles-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium"></a>

<br><br>

**Built while learning. Updated as I learn more.**

<sub>If these notes help you, consider leaving a ⭐ on the repository.</sub>

</div>
