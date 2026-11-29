# 🔐 CTF & Security Write-Ups

<br>

## `>_ Write-Ups`

**CTFs · Security Labs · Technical Notes**

<sub>A practical learning journal that documents the process, not just the flag.</sub>

<br>

[![TryHackMe](https://img.shields.io/badge/Platform-TryHackMe-C11111?style=for-the-badge\&logo=tryhackme\&logoColor=white)](../TryHackMe/) [![GitBook](https://img.shields.io/badge/GitBook-Read%20online-3884FF?style=for-the-badge\&logo=gitbook\&logoColor=white)](https://muhammad-zaid.gitbook.io/muhammad-zaid-ctf-docs/) [![MIT License](https://img.shields.io/badge/License-MIT-238636?style=for-the-badge)](../LICENSE/)

\
<br>

![Write-up count](https://img.shields.io/github/directory-file-count/muhammadzaid2009-sudo/Write-Ups/TryHackMe?type=file\&extension=md\&style=flat-square\&label=Write-ups\&color=0d1117\&labelColor=30363d) ![Last update](https://img.shields.io/github/last-commit/muhammadzaid2009-sudo/Write-Ups?style=flat-square\&label=Last%20update\&color=0d1117\&labelColor=30363d) ![Stars](https://img.shields.io/github/stars/muhammadzaid2009-sudo/Write-Ups?style=flat-square\&color=0d1117\&labelColor=30363d)

\
<br>

[**Browse write-ups**](./#-write-ups)  ·  [**Method**](./#-how-i-write-them)  ·  [**Roadmap**](./#-roadmap)  ·  [**Connect**](./#-connect)

<br>

### 📖 About

This is my collection of **CTF walkthroughs and cybersecurity lab notes**. I use it to document what I learn while practising enumeration, web security, Linux, privilege escalation, and other security concepts in authorized environments.

Every write-up aims to be useful beyond the final result: explain the approach, record important findings, and capture the lessons worth remembering.

<br>

### 🗂️ Write-ups

#### TryHackMe

* [Agent T](tryhackme/agent-t.md)
* [Hammer CTF](../TryHackMe/Hammer-CTF.md)
* [Operation Promotion](tryhackme/operation-promotion.md)
* [Recruite CTF](tryhackme/recruite-ctf.md)
* [Relevant CTF WriteUp](tryhackme/relevant-ctf-writeup.md)
* [RootMe CTF WriteUp](tryhackme/rootme-ctf-writeup.md)
* [Silent Monitor CTF](tryhackme/silent-monitor-ctf.md)
* [Simple CTF](tryhackme/simple-ctf.md)
* [Support CTF](tryhackme/support-ctf.md)
* [ToolsRus CTF](tryhackme/toolsrus-ctf.md)

> New walkthroughs are added as I complete and document more labs.

<br>

### 🧭 How I write them

Each write-up follows the same path, so they are easy to scan and compare.

```mermaid
flowchart LR
    A["🔍 Recon<br/>Scope & services"] --> B["🧪 Enumeration<br/>Dig into what's exposed"]
    B --> C["💥 Exploitation<br/>Foothold"]
    C --> D["⬆️ Privilege escalation<br/>Root / admin"]
    D --> E["📝 Lessons<br/>What I'd do differently"]
```

**Inside every write-up**

| Section             | What it contains                                        |
| ------------------- | ------------------------------------------------------- |
| **Overview**        | The room or machine, difficulty, and the goal.          |
| **Methodology**     | The steps I took and _why_ I took them.                 |
| **Key findings**    | The vulnerabilities or misconfigurations that mattered. |
| **Lessons learned** | Mistakes, dead ends, and what to check first next time. |
| **References**      | Docs and resources for going deeper.                    |

<br>

### 🎯 What you'll find

| Focus area             | What I document                                         |
| ---------------------- | ------------------------------------------------------- |
| 🔎 **Reconnaissance**  | Enumeration methodology and service discovery           |
| 🌐 **Web security**    | Common web vulnerabilities and testing observations     |
| 🐧 **Linux security**  | System exploration and privilege-escalation concepts    |
| 🪟 **Windows & AD**    | Windows environments and directory-service fundamentals |
| 🧩 **Problem solving** | Tool usage, troubleshooting, and lessons learned        |

<br>

### 📚 How to use this repo

1. Open a challenge from the list above.
2. Follow the methodology and technical notes.
3. Review the key findings and lessons learned.
4. Use the references to explore the concepts further.

> \[!NOTE] Write-ups are learning notes. Challenge environments, tools, and exact steps can change, so always validate details in your own authorized lab.

<br>

### 🗺️ Roadmap

* [x] Build a foundation through TryHackMe rooms and guided labs
* [ ] Continue practising web security with PortSwigger Web Security Academy
* [ ] Expand hands-on practice with Hack The Box
* [ ] Document more Windows and Active Directory labs
* [ ] Build and test a personal lab environment
* [ ] Add more focused notes on detection, investigation, and remediation

<br>

### ⚠️ Disclaimer

> \[!WARNING] All material here is shared for **educational purposes** and is based on CTFs, intentionally vulnerable systems, and environments where testing is authorized.
>
> Only test systems that you own or have explicit permission to assess. Do not use these notes to access or disrupt systems without authorization.

<br>

### 🤝 Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Muhammad%20Zaid-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)](https://www.linkedin.com/in/muhammad-zaid2009/) [![TryHackMe](https://img.shields.io/badge/TryHackMe-muhammadzaid2009-212C42?style=for-the-badge\&logo=tryhackme\&logoColor=white)](https://tryhackme.com/p/muhammadzaid2009) [![GitHub](https://img.shields.io/badge/GitHub-muhammadzaid2009--sudo-181717?style=for-the-badge\&logo=github\&logoColor=white)](https://github.com/muhammadzaid2009-sudo) [![Medium](https://img.shields.io/badge/Medium-Articles-000000?style=for-the-badge\&logo=medium\&logoColor=white)](https://medium.com/@muhammadzaid2009)

\
<br>

**Built while learning. Updated as I learn more.**

<sub>If these notes help you, consider leaving a ⭐ on the repository.</sub>
