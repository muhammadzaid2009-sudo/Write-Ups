# Footprints in the Snow | AoC 2026 | Day 16 | TryHackMe

<img width="1914" height="647" alt="image" src="https://github.com/user-attachments/assets/de16000b-5401-43cb-92a2-a326928e25de" />

🔗 **Room:** https://tryhackme.com/room/loganalysis-aoc2026-84rlodr7fx

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 16 |
| **Tools Used** | `ssh`, `cat`, `grep` |
| **Skills** | SSH authentication, brute-force detection, Linux auth log analysis |

---

## 📑 Table of Contents

1. [Task 1 | Introduction](#task-1--introduction)
2. [Task 2 | Starting From Basics](#task-2--starting-from-basics)
3. [Task 3 | Threat Actor's Side](#task-3--threat-actors-side)
4. [Task 4 | Ready to Detect](#task-4--ready-to-detect)

---

## Task 1 | Introduction

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/47016227-62a3-469a-b70e-320be4a1c06e" />

The town of Wareville is under attack again. The GET Bandits have found a forgotten server connected to the town's network, and they are trying to break into it. McSkidy's SOC team detected hundreds of failed login attempts coming from an unknown machine, but before they could block the attacker, the system was compromised.

Inside the server is valuable information about the attackers' next move. The only way to uncover whether the threat actor successfully logged in is to investigate the login attempts, understand how attackers break into systems, and recover the credentials they used.

**Mission:** help McSkidy investigate the compromised server, understand how brute-force attacks work, and learn how defenders detect and prevent them.

### 🎯 Learning Objectives

- Understand what SSH is and how remote authentication works
- Learn how attackers perform password brute-force attacks against SSH services
- Recognise brute-force activity inside authentication logs
- Understand how to defend SSH servers against password attacks

### 🖥️ Connecting to the Machine

Before moving forward, review the questions in the connection card shown below:

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/f23100f0-74e9-4f08-b49c-41bcdcfec33b" />

| Field | Value |
| :--- | :--- |
| Username | `analyst` |
| Password | `Analyst123!` |
| IP address | `MACHINE_IP` |
| Connection via | SSH |

---

## Task 2 | Starting From Basics

Before investigating the attack, we need to understand the service the attackers targeted. The GET Bandits did not access the server directly. They connected remotely using **SSH**.

SSH is a protocol that lets users securely connect to another computer over a network. System administrators use it every day to manage servers, update software, transfer files, and troubleshoot machines without being physically in front of them.

When someone connects through SSH, the server asks for proof of identity. This process is called **authentication**. The user provides credentials, usually a username and password, and the SSH server checks whether they are correct. If they match, access is granted. If not, the attempt is rejected.

### 🔐 How SSH Authentication Works

Imagine a locked door protecting a server. The username is the name written on the keycard, and the password is the secret code needed to open the lock. SSH checks both before allowing entry.

| Step | Description |
| :--- | :--- |
| 1. Connection | A user connects to the SSH service running on a server. |
| 2. Username | The user provides the account name they want to access. |
| 3. Password | The user provides a password to prove they own the account. |
| 4. Verification | The SSH server checks whether the credentials are correct. |
| 5. Access | A successful login creates a remote shell session. |

On Linux, the most common way to connect is the `ssh` command:

```bash
ssh username@server_ip
```

The command tells the SSH client which account to use and which server to contact. The server then asks for the password before deciding whether to allow access.

### 🔑 Password Authentication vs Key Authentication

SSH can verify users in different ways. The two most common are **password** and **SSH key** authentication.

**Password authentication** relies on a secret phrase the user remembers. It is convenient, but passwords can be guessed. Weak, reused, or common passwords give attackers a chance to break in through repeated attempts.

**SSH key authentication** works differently. The user proves their identity with a pair of cryptographic keys: a **private key** kept secret by the user and a **public key** stored on the server. Because the private key cannot realistically be guessed, this method is much harder to attack.

With keys, the SSH client uses the private key stored on the user's machine, and the server checks whether it has the matching public key configured for that account. If the pair is valid, access is granted without asking for a password.

```bash
ssh -i id_rsa.pem username@server_ip
```

The `-i` option tells the SSH client which private key file to use. Here, `id_rsa.pem` is the private key that proves the user's identity.

> [!NOTE]
> The main difference: password authentication requires the user to prove they **know a secret**, while key authentication requires the user to prove they **possess the correct private key**.

| Authentication Method | Strength | Weakness |
| :--- | :--- | :--- |
| Password | Simple and easy to deploy | Can be guessed through brute-force attacks |
| SSH Keys | Strong cryptographic protection | Requires careful key management |

### 🎯 Why Attackers Target SSH

A successful SSH login gives attackers a real account on the system. Unlike attacks that exploit a single application, an SSH compromise provides a remote command line where attackers can explore files, steal information, install tools, and move deeper into a network.

### 🔌 Connect to the Compromised Host

Now let's connect to the compromised server, the same VM started in Task 1:

```bash
user@tryhackme:~$ ssh analyst@10.112.185.203
analyst@10.112.185.203 password: # Using Analyst123! password
```

### ✅ Questions and Answers

#### Q1. What UID number do you see after running the `id` command on the compromised host?

<img width="1905" height="602" alt="image" src="https://github.com/user-attachments/assets/efda12d2-3e2e-4747-8a11-4b7280ec89c7" />

**Answer:** `1002`

---

## Task 3 | Threat Actor's Side

McSkidy now understands what the GET Bandits targeted, but one question remains: how did they get past the login screen? They did not exploit a flaw in the server. They relied on a much simpler idea: **keep trying passwords until one works.**

This technique is called a **brute-force attack**: the attacker tries many possible passwords or keys until they find the correct one. They do not need to know the password beforehand; they rely on repeated guesses and automation.

Although simple, it becomes extremely effective against weak passwords. A password like `password123` or `welcome1` may take only seconds to find with automated tools.

### ⚔️ How SSH Brute-Force Attacks Work

The attacker needs three main pieces of information:

- **The target server:** the IP address or hostname running the SSH service
- **The username:** the account they want to access
- **A list of possible passwords:** a collection of common or stolen passwords to test

| Step | Description |
| :--- | :--- |
| 1. Find SSH | The attacker discovers a server with SSH exposed. |
| 2. Choose a username | The attacker identifies a possible account to target. |
| 3. Try passwords | Automated tools test many password combinations. |
| 4. Find a match | A successful password provides access to the account. |

### ✋ Manual Password Guessing

An attacker could try logins by hand with the `ssh` command, but this is slow and unrealistic when hundreds or thousands of passwords need testing.

```bash
attacker@machine:~$ ssh admin@10.10.10.10
admin@10.10.10.10's password:

Permission denied, please try again.
```

Repeating this by hand would take far too long, which is why attackers use automated tools.

### 🤖 Automating the Attack with Hydra

One of the most common tools for password brute-force testing is **Hydra**, a fast login cracker that supports many network services, including SSH, FTP, HTTP, and more.

> [!NOTE]
> Security professionals also use tools like Hydra during **authorised** penetration tests to find weak passwords before attackers do.

Basic syntax for testing SSH credentials:

```bash
hydra -l username -P passwords.txt ssh://server_ip
```

| Option | Meaning |
| :--- | :--- |
| `-l` | Specifies the username to test |
| `-P` | Provides a file containing password guesses |
| `ssh://` | The service being tested |
| `server_ip` | The target machine address |

### 🧪 Walking Through an Example

Imagine an attacker has discovered an SSH server and believes the username is `it-backup`. They also have a small password list containing common passwords.

```bash
attacker@machine:~$ hydra -l it-backup -P wordlist.txt ssh://10.81.116.39

Hydra v9.5 (c) 2023 by van Hauser/THC & David Maciejak - Please do not use in military or secret service organizations, or for illegal purposes (this is non-binding, these *** ignore laws and ethics anyway).

Hydra (https://github.com/vanhauser-thc/thc-hydra) starting at 2026-07-27 12:22:00
[DATA] max 16 tasks per 1 server, overall 16 tasks, 99 login tries (l:1/p:99), ~7 tries per task
[DATA] attacking ssh://10.81.116.39:22/
[22][ssh] host: 10.81.116.39   login: it-backup   password: Password321!
1 of 1 target successfully completed, 1 valid password found
```

The important line is the one reporting a valid login:

```
login: it-backup   password: Password321!
```

The attacker now has working credentials and can connect through SSH. The SSH service itself was secure; the password protecting the account was simply easy to guess.

### 📈 Why Brute-Force Attacks Succeed

A brute-force attack does not break encryption or bypass SSH security. It succeeds when account protection is weak enough for repeated guesses to eventually reveal the password. Key factors:

| Factor | Why it matters |
| :--- | :--- |
| **Password strength** | Short and common passwords are much easier to guess |
| **Password reuse** | A leaked password from another service may also work on SSH |
| **Available information** | Knowing usernames or organisation details helps attackers narrow their guesses |
| **Automation** | Tools like Hydra can make thousands of attempts much faster than a human |

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Which tool do attackers regularly use for brute-force attacks? | `Hydra` |

---

## Task 4 | Ready to Detect

The GET Bandits may have tried to hide, but every action left traces. When someone connects to a Linux server through SSH, the system records details about the login attempt. These records are called **authentication logs**. They hold information about successful logins, failed password attempts, invalid usernames, and other authentication events.

For defenders, these logs are like a security camera: they do not stop an attacker, but they provide evidence of what happened and can reveal suspicious behaviour.

### 📜 Understanding SSH Authentication Logs

On many Linux systems, SSH authentication events are stored in `/var/log/auth.log`. Analysts regularly review this file when investigating suspicious login activity.

```bash
cat /var/log/auth.log
```

<img width="1920" height="879" alt="image" src="https://github.com/user-attachments/assets/cb7596c4-f3ef-4583-9789-50d24ce76089" />

Each line describes what happened during a login attempt. The most important parts:

| Log Entry | Meaning |
| :--- | :--- |
| `Failed password` | A login attempt was made, but the password was incorrect. |
| `invalid user` | The username does not exist on the system. |
| `Accepted password` | A successful password login occurred. |

### 🚨 Spotting Brute-Force Behaviour

A single failed login is not unusual: users forget passwords or mistype usernames. The warning sign is **hundreds of failed attempts close together.**

Common patterns during a brute-force attack:

- The same IP address making many login attempts
- Repeated attempts against the same username
- Attempts against many different usernames
- A successful login after many failures

Example of a clear attack pattern:

```
Failed password for admin from 10.10.10.50 port 42100 ssh2
Failed password for admin from 10.10.10.50 port 42101 ssh2
Failed password for admin from 10.10.10.50 port 42102 ssh2
Failed password for backup from 10.10.10.50 port 42103 ssh2
Accepted password for backup from 10.10.10.50 port 42104 ssh2
```

The key clue is the repeated attempts from the same source. The final successful login suggests the attacker eventually found valid credentials.

### 🔎 Filtering Logs Efficiently

Real authentication logs can contain thousands of lines. Instead of reading everything, investigators use command-line tools. The `grep` command searches text and displays only lines matching a keyword.

Search for failed SSH attempts:

```bash
grep "Failed password" /var/log/auth.log
```

Search for successful logins:

```bash
grep "Accepted password" /var/log/auth.log
```

Combining failed and successful login information tells the complete story: who tried to access the system, how many attempts were made, and whether the attacker eventually succeeded.

> [!WARNING]
> This type of investigation works well when **password-based** authentication is used. It may not give the same visibility when authentication is performed with **keys** instead of passwords.

### 🕵️ Now Help McSkidy

McSkidy now has access to the compromised server logs. She needs to determine what happened: where the attack came from, which account was targeted, and whether the GET Bandits successfully logged in.

Open the authentication logs and investigate the SSH activity in `/var/log/auth.log.1`. Look for repeated failed attempts, identify suspicious IP addresses, and find the successful login that reveals whether the attackers reached the system.

### ✅ Questions and Answers

#### Q1. Was the server actually under a brute-force attack? (Answer Format: Yea/Nay)

**Answer:** `Yea`

#### Q2. Which IP address was used for the brute-force attack?

<img width="1901" height="760" alt="image" src="https://github.com/user-attachments/assets/2fee2f0b-52ff-457a-b441-d6bfad3c3f5c" />

**Answer:** `192.168.130.54`

#### Q3. Which users were targeted by the brute-force attack? List them in alphabetical order.

<img width="1904" height="760" alt="image" src="https://github.com/user-attachments/assets/3cb45886-9798-40bb-a40f-8e52f0f2fa34" />

**Answer:** `it-admin, it-backup, it-support`

#### Q4. Which of the user accounts actually exists on the system?

<img width="1873" height="384" alt="image" src="https://github.com/user-attachments/assets/2ff0f615-13bd-4bbd-9a3b-d2c9f189b08c" />

**Answer:** `it-support`

#### Q5. When was the active user's password first cracked during the brute-force attack? (Answer Format: YYYY-MM-DD HH:MM:SS)

**Answer:** `2026-07-28 10:27:29`

### 🧾 Summary of Findings

| Finding | Value |
| :--- | :--- |
| Brute-force attack confirmed | Yea |
| Attacker IP | `192.168.130.54` |
| Targeted users | `it-admin`, `it-backup`, `it-support` |
| Account that exists | `it-support` |
| Password first cracked | `2026-07-28 10:27:29` |

### 🔖 Quick Reference

| Goal | Command |
| :--- | :--- |
| Connect over SSH | `ssh username@server_ip` |
| Connect with a private key | `ssh -i id_rsa.pem username@server_ip` |
| Read the auth log | `cat /var/log/auth.log` |
| Find failed logins | `grep "Failed password" /var/log/auth.log` |
| Find successful logins | `grep "Accepted password" /var/log/auth.log` |
