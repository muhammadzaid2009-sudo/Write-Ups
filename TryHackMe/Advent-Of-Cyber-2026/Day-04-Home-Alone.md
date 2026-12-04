# 🏠 Home Alone | Advent of Cyber 2026

<p align="center">
  <img src="https://github.com/user-attachments/assets/8d73d535-cb3a-4a27-b538-1dfdcc95263f" alt="Home Alone - Advent of Cyber 2026" width="100%">
</p>

<p align="center">
  <b>TryHackMe | Linux Fundamentals | System Enumeration | Bash Scripting</b>
</p>

---

## 📌 Room Information

| Category | Details |
|---|---|
| Platform | [TryHackMe](https://tryhackme.com/) |
| Event | Advent of Cyber 2026 |
| Room | Home Alone |
| Difficulty | Beginner |
| Primary Focus | Linux Command Line |
| Operating System | Ubuntu 24.04.4 LTS |
| Status | Completed |

**Room Link:** [Home Alone - TryHackMe](https://tryhackme.com/room/linuxcli-aoc2026-h0bct7wopg)

## 📖 Introduction

In this challenge, we join McSkidy as she investigates an old, forgotten machine inside the Wareville Data Centre.

During a routine inventory check, she discovers an abandoned test machine that has been running unattended for more than a year. Fortunately, she still remembers the credentials.

What initially looks like a simple inventory task turns into an investigation of her forgotten project, ECTO1.

Throughout this room, we use fundamental Linux commands to explore the filesystem, identify the current user and hostname, inspect system resources, investigate running services, and examine a Bash script.

This walkthrough documents each step, explains the commands used, and highlights the important findings.

## 🎯 Learning Objectives

By completing this room, we learn how to:

- Navigate the Linux filesystem.
- Identify the current user and hostname.
- Read files directly from the terminal.
- Check Linux distribution and system information.
- Monitor memory and disk usage.
- Investigate running services using `systemctl`.
- Navigate directories and inspect web server files.
- Read and understand Bash scripts.
- Identify sensitive information within a script.

---

# Task 1 | Introduction

## 1. Connecting to the Machine

Before starting the investigation, we need to connect to the target machine.

The room provides an environment through TryHackMe. Once the machine is deployed, we can access it through the AttackBox or our own terminal.

<p align="center">
  <img src="https://github.com/user-attachments/assets/25392127-9624-411a-8546-eeb3b0c83435" alt="Task 1 - Introduction" width="100%">
</p>

### Connection Details

Review the connection information provided by the room.

<p align="center">
  <img src="https://github.com/user-attachments/assets/55a3d427-4b0d-49c4-9511-a438df7a753b" alt="Machine connection details" width="100%">
</p>

**Credentials**

> These credentials are provided by the lab and are only needed when connecting from your own machine.

| Parameter | Value |
|---|---|
| Username | `mcskidy` |
| Password | `gh05t3d@out` |
| IP Address | Your deployed machine IP |

### Connecting Through SSH

SSH (Secure Shell) allows us to establish an encrypted connection to a remote Linux machine.

Use the following command:

```bash
ssh mcskidy@MACHINE_IP
```

Replace `MACHINE_IP` with the IP address assigned to your deployed machine.

Once connected successfully, we can begin investigating the system.

**Reference:** [OpenSSH Documentation](https://www.openssh.com/manual.html)

---

# Task 2 | Old Ghosts

After connecting to the machine, McSkidy begins investigating the system to understand where she is and what is running on it.

We will follow the same process, starting with basic Linux enumeration.

## 2.1 | Identifying Our Current Location

The first step is to determine our current working directory.

### Command: `pwd`

The `pwd` command stands for **Print Working Directory**. It displays the absolute path of the directory we are currently working in.

```bash
mcskidy@ECTO1-WEB:~$ pwd
/home/mcskidy
```

**Output Analysis**

The output indicates that our current location is:

```text
/home/mcskidy
```

This is the home directory of the `mcskidy` user.

Knowing our current location is important when navigating a Linux filesystem, especially when investigating an unfamiliar machine.

### Listing Directory Contents

Next, we need to identify which files and directories are present in the current location.

### Command: `ls`

The `ls` command lists the contents of a directory.

```bash
mcskidy@ECTO1-WEB:~$ ls
notes.txt
```

**Output Analysis**

Only one file is present:

```text
notes.txt
```

This file might contain useful information about the machine, so we will inspect it later.

Some useful variations of the `ls` command include:

| Command | Description |
|---|---|
| `ls` | Lists directory contents. |
| `ls -l` | Displays detailed information, including permissions, ownership and file size. |
| `ls -a` | Displays hidden files and directories. |
| `ls -la` | Displays all files, including hidden files, in detailed format. |

**References:**
- [GNU Coreutils - Directory Listing](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html)
- [Linux `ls` Manual](https://man7.org/linux/man-pages/man1/ls.1.html)

---

## 2.2 | Wait, I Know You

Now that we know our current location, we need to identify the user account and the machine itself.

This is a common first step during Linux enumeration.

### Command: `whoami`

The `whoami` command displays the username of the account currently running the shell.

```bash
mcskidy@ECTO1-WEB:~$ whoami
mcskidy
```

**Output Analysis**

We are currently logged in as:

```text
mcskidy
```

### Command: `hostname`

The `hostname` command displays the system's hostname.

```bash
mcskidy@ECTO1-WEB:~$ hostname
ECTO1-WEB
```

**Output Analysis**

The hostname of the target machine is:

```text
ECTO1-WEB
```

This tells us that we are working on a machine named `ECTO1-WEB`.

### Checking System Uptime

Next, McSkidy wants to determine how long the machine has been running.

### Command: `uptime -p`

The `uptime` command displays how long a system has been running since its last boot.

The `-p` option formats the result into a more readable form.

```bash
mcskidy@ECTO1-WEB:~$ uptime -p
up 397 days, 16 hours, 51 minutes
```

**Output Analysis**

The machine has been running for:

- 397 days
- 16 hours
- 51 minutes

This is an important finding because it indicates that the machine has been running for more than a year without a reboot.

An extended uptime is not automatically a security vulnerability, but an unattended system deserves further investigation because it may have missed maintenance, updates, or routine security checks.

**References:**
- [Linux `whoami` Manual](https://man7.org/linux/man-pages/man1/whoami.1.html)
- [Linux `hostname` Manual](https://man7.org/linux/man-pages/man1/hostname.1.html)
- [Linux `uptime` Manual](https://man7.org/linux/man-pages/man1/uptime.1.html)

---

## 2.3 | The Old Note

Remember the `notes.txt` file we discovered earlier?

Now it is time to inspect its contents.

### Command: `cat`

The `cat` command displays the contents of a file directly in the terminal.

It is particularly useful when working with short text files.

```bash
mcskidy@ECTO1-WEB:~$ cat notes.txt
```

**File Contents**

```text
2025-11-02 23:07
starting development
TODO: think of a name

2025-11-09 21:47
things are not great, branching is horrible
might need to use regex
thought of calling it ELIZA but could be misleading
TECHNO does not sound right either
TODO: find a proper name

2025-11-15 01:17
it does something, not sure what
answers are all over the place
named it ECTO1 in the end, it sounds nice
TODO: polish the interface

2025-11-16 16:40
milk
potatoes
eggs
candy
TODO: use a real grocery list app

2025-11-30 11:56
leaving everything running before the holidays
hope nothing breaks
TODO: add guardrails
```

**Analysis**

The notes reveal several interesting details about the machine:

1. **Development started:** The project was initially started on November 2, 2025.
2. **Project development:** The developer experimented with different names and considered using regular expressions.
3. **Project identification:** The project was eventually named `ECTO1`.
4. **Development concerns:** The notes mention that the project needed improvements to its interface and guardrails.
5. **Abandoned system:** The final entry indicates that everything was left running before the holidays.

The notes suggest that this machine was used for developing a project called ECTO1, which was eventually forgotten.

---

## 2.4 | A Quick System Check

After discovering the notes, McSkidy decides to inspect the machine's overall health.

As security analysts, checking the operating system, memory, disk usage, and running services helps us understand the environment before investigating individual applications.

### Checking the Linux Distribution

#### Command: `lsb_release -a`

The `lsb_release` command displays information about the installed Linux distribution.

The `-a` option displays all available distribution information.

```bash
mcskidy@ECTO1-WEB:~$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 24.04.4 LTS
Release:        24.04
Codename:       noble
```

**Output Analysis**

The machine is running:

| Information | Result |
|---|---|
| Distribution | Ubuntu |
| Version | 24.04.4 LTS |
| Release | 24.04 |
| Codename | Noble |

This confirms that the target machine is running Ubuntu 24.04.4 LTS.

The message `No LSB modules are available` does not prevent us from identifying the distribution because the remaining information is displayed successfully.

### Checking Memory Usage

#### Command: `free -h`

The `free` command displays information about system memory usage.

The `-h` option stands for human-readable and displays memory values in units such as MB and GB.

```bash
mcskidy@ECTO1-WEB:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:           435Mi       282Mi       7.6Mi       1.2Mi       180Mi       153Mi
Swap:             0B          0B          0B
```

**Output Analysis**

| Field | Meaning |
|---|---|
| Total | Total available physical memory. |
| Used | Memory currently in use. |
| Free | Completely unused memory. |
| Shared | Memory used by shared memory mechanisms. |
| Buff/cache | Memory used for buffers and cache. |
| Available | Estimated memory available for new applications without swapping. |

The machine has approximately 435 MiB of RAM.

Although only 7.6 MiB is listed as free, the available memory is 153 MiB. This is because Linux uses otherwise unused memory for buffers and caching.

There is also no swap space configured.

### Checking Disk Usage

#### Command: `df -h`

The `df` command displays available and used disk space for mounted filesystems.

The `-h` option makes the output easier to read.

```bash
mcskidy@ECTO1-WEB:~$ df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        20G   17G  2.5G  88% /
tmpfs           218M     0  218M   0% /dev/shm
tmpfs            88M   852K   87M   1% /run
tmpfs           5.0M     0  5.0M   0% /run/lock
tmpfs            44M    12K   44M   1% /run/user/1001
```

**Output Analysis**

The root filesystem has the following statistics:

| Parameter | Value |
|---|---|
| Total Size | 20 GB |
| Used Space | 17 GB |
| Available Space | 2.5 GB |
| Usage | 88% |

The root filesystem is already 88% full.

This is worth investigating because limited disk space can eventually affect application performance, logging, and normal system operations.

McSkidy suspects that log rotation may have been neglected.

However, the output alone does not establish which files are consuming the space.

**References:**
- [Ubuntu Documentation](https://documentation.ubuntu.com/)
- [Linux `free` Manual](https://man7.org/linux/man-pages/man1/free.1.html)
- [Linux `df` Manual](https://man7.org/linux/man-pages/man1/df.1.html)

---

## 2.5 | Investigating Running Services

After checking the system resources, McSkidy discovers something interesting: the machine has a web server running.

Before investigating it, we need to understand how Linux services work.

### Command: `systemctl status`

`systemctl` is a command-line utility used to manage and inspect services and other units controlled by systemd.

Running the following command displays the overall system status:

```bash
mcskidy@ECTO1-WEB:~$ systemctl status
```

**Output**

```text
● ECTO1-WEB
    State: degraded
    Units: 421 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 1 units
    Since: Sun 2025-11-02 20:07:44 UTC; 376 days ago
  systemd: 255.4-1ubuntu8.16
   CGroup: /
           ├─init.scope
           │ └─1 /sbin/init
           ├─system.slice
           │ ├─acpid.service
           │ │ └─574 /usr/sbin/acpid
           │ ├─apache2.service
           │ │ ├─693 /usr/sbin/apache2 -k start
           [...]
```

**Important Findings**

There are two details worth noting:

- The system state is reported as `degraded`.
- One systemd unit has failed.

The `degraded` state indicates that at least one unit is in a failed state. We would need to investigate the failed unit separately to determine its identity and cause.

More importantly, we can see `apache2.service` listed among the running services.

This indicates that Apache is running on the machine.

### Checking the Apache Service

Now that we have identified Apache, we can inspect its individual service status.

#### Command: `systemctl status apache2`

```bash
mcskidy@ECTO1-WEB:~$ systemctl status apache2
```

**Output**

```text
● apache2.service - The Apache HTTP Server
     Loaded: loaded (/usr/lib/systemd/system/apache2.service; enabled; preset: enabled)
     Active: active (running) since Sun 2025-11-02 20:07:58 UTC; 376 days ago
       Docs: https://httpd.apache.org/docs/2.4/
   Main PID: 693 (apache2)
      Tasks: 56 (limit: 494)
     Memory: 8.0M (peak: 8.7M)
        CPU: 201ms
     CGroup: /system.slice/apache2.service
             ├─693 /usr/sbin/apache2 -k start
             ├─695 /usr/sbin/apache2 -k start
             ├─696 /usr/sbin/apache2 -k start
             └─697 /usr/sbin/apache2 -k start
```

**Output Analysis**

| Field | Result |
|---|---|
| Service | apache2.service |
| Status | Active (running) |
| Enabled | Yes |
| Main PID | 693 |
| Tasks | 56 |
| Memory Usage | 8.0 MB |
| CPU Time | 201 ms |

The most important line is:

```text
Active: active (running)
```

This confirms that the Apache HTTP Server is currently running.

Apache is a web server responsible for handling HTTP requests and serving web content to clients.

The service has also been enabled, meaning it is configured to start automatically during system boot.

**Investigation Finding:** We have identified an active Apache web server that has been running for an extended period. The next step is to inspect its web directory and understand what it is hosting.

**Reference:** [Apache HTTP Server Documentation](https://httpd.apache.org/docs/2.4/)

---

## 2.6 | Finding the Ghost

Now that we have identified Apache, we need to investigate its web directory.

On Ubuntu, Apache commonly stores its default web content under:

```text
/var/www/
```

We can navigate to this directory using the `cd` command.

### Command: `cd`

The `cd` command stands for **Change Directory**.

It allows us to move between directories in the Linux filesystem.

```bash
mcskidy@ECTO1-WEB:~$ cd /var/www/
```

Now, let's list the directory contents.

```bash
mcskidy@ECTO1-WEB:/var/www$ ls
ecto1  html
```

**Output Analysis**

We discover two directories:

- `ecto1`
- `html`

The `ecto1` directory looks particularly interesting, so we move into it.

```bash
mcskidy@ECTO1-WEB:/var/www$ cd ecto1
```

Next, we list its contents:

```bash
mcskidy@ECTO1-WEB:/var/www/ecto1$ ls
call-ecto1.sh  index.html  quotes.txt
```

**Files Discovered**

| File | Description |
|---|---|
| `call-ecto1.sh` | Bash shell script. |
| `index.html` | HTML file used for web content. |
| `quotes.txt` | Text file containing quotes. |

The file `call-ecto1.sh` immediately catches our attention.

A Bash script can contain multiple commands and functions that automate tasks or implement application logic.

Unlike an HTML file, this script contains executable shell instructions.

---

## 2.7 | Inspecting the Bash Script

McSkidy recognizes the script and decides to investigate what it actually does.

To understand the contents of the script, we need to read it.

### Understanding the `less` Command

The `less` command allows us to read large files page by page without printing the entire contents at once.

It is particularly useful when investigating longer configuration files and scripts.

We can use it directly:

```bash
mcskidy@ECTO1-WEB:/var/www/ecto1$ less call-ecto1.sh
```

Alternatively, the original walkthrough uses a pipeline:

```bash
mcskidy@ECTO1-WEB:/var/www/ecto1$ cat call-ecto1.sh | less
```

### Understanding Pipes (`|`)

A pipe connects two commands.

It takes the standard output of the first command and passes it as standard input to the second command.

In our example:

```bash
cat call-ecto1.sh | less
```

The process works as follows:

1. `cat` reads the contents of `call-ecto1.sh`.
2. The pipe (`|`) sends that output to `less`.
3. `less` displays the file page by page.
4. We can navigate through the file using the arrow keys.
5. Press `q` to exit.

**Beginning of the Script**

```bash
#!/bin/bash
# call-ecto1.sh - dual CLI/CGI script.

QUOTES_FILE="/var/www/ecto1/quotes.txt"

urldecode() {
    local data="${1//+/ }"
    printf '%b' "${data//%/\\x}"
}
[...]
```

The script begins by specifying Bash as its interpreter.

We can also identify a variable:

```bash
QUOTES_FILE="/var/www/ecto1/quotes.txt"
```

This variable stores the location of the quotes file.

The script also defines a function called `urldecode()`, which is intended to decode URL-encoded input.

The remaining script contains additional application logic, including the pattern-matching functionality mentioned in the challenge.

### What We Discover

While inspecting the script, McSkidy realizes that ECTO1 was an old project she had developed.

It was not a real AI system. Instead, it relied on keyword-based pattern matching to generate responses.

The most important discovery is that the script contains a secret.

We need to identify it to complete the task.

**Reference:** [GNU Bash Manual](https://www.gnu.org/software/bash/manual/bash.html)

---

## 2.8 | Questions and Answers

### Question 1

**What is the secret revealed in the script file?**

<p align="center">
  <img src="https://github.com/user-attachments/assets/e9ddf4d6-d1b9-487e-8955-afc8f7d0f852" alt="Secret revealed in the call-ecto1.sh script" width="100%">
</p>

<details>
<summary>Click to reveal the answer</summary>

`THM{m3rry_chr1stm4s_mcsk1dy}`

</details>

---

# Task 3 | Epilogue

After completing the investigation, McSkidy has finally discovered what happened to her forgotten project.

The old machine was still running Apache, the project was still present, and the original development notes revealed how ECTO1 came into existence.

<p align="center">
  <img src="https://github.com/user-attachments/assets/a8bb5516-f628-4bba-9eab-6cb89449f2e7" alt="Home Alone - Epilogue" width="100%">
</p>

Although the investigation started as a simple system inventory, it helped uncover an abandoned project and highlighted the importance of regularly monitoring and maintaining systems.

With the machine investigated, McSkidy can now focus on securing Wareville.

---

# 🧠 Key Takeaways

This room provided practical experience with several fundamental Linux commands.

Here is a quick reference of everything covered during the investigation.

| Command | Purpose |
|---|---|
| `pwd` | Display the current working directory. |
| `ls` | List directory contents. |
| `ls -la` | List all files, including hidden files, with detailed information. |
| `whoami` | Identify the current user. |
| `hostname` | Display the machine's hostname. |
| `uptime -p` | Display system uptime in a readable format. |
| `cat` | Display file contents. |
| `lsb_release -a` | Identify the Linux distribution. |
| `free -h` | Check memory usage. |
| `df -h` | Check filesystem disk usage. |
| `systemctl status` | Display overall system status. |
| `systemctl status apache2` | Inspect the Apache service. |
| `cd` | Change the current directory. |
| `less` | Read files page by page. |
| `cat file \| less` | Pipe file contents into a paginated viewer. |

## 🔍 Important Investigation Findings

During the challenge, we identified the following information:

| Finding | Result |
|---|---|
| Current User | `mcskidy` |
| Hostname | `ECTO1-WEB` |
| Working Directory | `/home/mcskidy` |
| Linux Distribution | Ubuntu 24.04.4 LTS |
| System Uptime | 397 days, 16 hours, 51 minutes |
| RAM | 435 MiB |
| Root Disk Usage | 88% |
| System State | Degraded |
| Failed Units | 1 |
| Web Server | Apache |
| Apache Status | Active (running) |
| Project Directory | `/var/www/ecto1` |
| Project Script | `call-ecto1.sh` |

---

# 📚 Further Learning Resources

If you want to strengthen your Linux command-line knowledge beyond this room, the following resources are worth exploring.

| Resource | What You Will Learn |
|---|---|
| [TryHackMe - Linux Fundamentals Part 1](https://tryhackme.com/room/linuxfundamentalspart1) | Linux basics, terminal usage and filesystem navigation. |
| [TryHackMe - Linux Fundamentals Part 2](https://tryhackme.com/room/linuxfundamentalspart2) | Users, groups, permissions and processes. |
| [TryHackMe - Linux Fundamentals Part 3](https://tryhackme.com/room/linuxfundamentalspart3) | Common Linux administration and security concepts. |
| [Linux Journey](https://linuxjourney.com/) | Interactive Linux learning from beginner to advanced topics. |
| [OverTheWire - Bandit](https://overthewire.org/wargames/bandit/) | Practical Linux command-line exercises. |
| [GNU Bash Manual](https://www.gnu.org/software/bash/manual/bash.html) | Bash scripting and shell functionality. |
| [Linux Manual Pages](https://man7.org/linux/man-pages/) | Detailed documentation for Linux commands. |

### What's Next?

I recommend continuing with **Linux Fundamentals Part 1** and then moving on to the Bandit wargame.

Both will help build a stronger foundation in Linux, which is particularly useful when working with servers, investigating security incidents, and performing penetration testing.

---

## 🏁 Conclusion

**Home Alone** was a good introduction to Linux system enumeration.

Rather than simply running commands to obtain answers, we learned how to use their output to understand a machine's environment.

We identified the current user, inspected system resources, investigated an active Apache service, navigated the web directory, and examined a Bash script to uncover the final secret.

These are fundamental skills that are useful in both system administration and cybersecurity.

**Room Completed!**

<p align="center">
  <b>Thanks for reading!</b>
  <br>
  <i>Keep learning, keep exploring, and keep hacking responsibly.</i>
</p>

---

<p align="center">
  <b>Author: Muhammad Zaid</b>
  <br>
  <a href="https://github.com/muhammadzaid2009-sudo">GitHub</a> |
  <a href="https://muhammad-zaid-portfolio-one.vercel.app/">Portfolio</a> |
  <a href="https://www.linkedin.com/in/muhammad-zaid2009/">LinkedIn</a>
</p>
