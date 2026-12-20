# Casing the Joint | AoC 2026 | Day 20 | TryHackMe

<img width="1920" height="717" alt="image" src="https://github.com/user-attachments/assets/f13ff2ce-1891-4540-9cda-a114758fda8f" />

🔗 **Room:** https://tryhackme.com/room/nmap-aoc2026-qd4d569xun

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 20 |
| **Tools Used** | [`nmap`](https://nmap.org/), [`nc` (netcat)](https://en.wikipedia.org/wiki/Netcat), `curl`, browser View Source |
| **Skills** | TCP and UDP port scanning, service/version detection, banner grabbing, [port knocking](https://en.wikipedia.org/wiki/Port_knocking) |

---

## 📑 Table of Contents

1. [Task 1 | Introduction](#task-1--introduction)
2. [Task 2 | A Knock before Christmas](#task-2--a-knock-before-christmas)
3. [Quick Reference](#-quick-reference)
4. [References](#-references)

---

## Task 1 | Introduction

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/26dc66d3-8e19-42c1-aa99-fdecabb3ae1b" />

It's Week 3 of Advent of Cyber 2026, and Wareville is dark. **Techo** has seized the town's power grid control server and locked down access, cutting electricity to thousands of homes right before the holidays. McSkidy and Echo are done playing defence. It's time to hit back.

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/c0812458-c6f2-4575-91e1-3d39e3a6c013" />

Before she can do anything, McSkidy needs to know what she's up against. The seized server is live on the network, and somewhere on it is a **control channel**, a hidden port the Bandits are using to maintain access to the grid. Find that channel and you've found the way back in. This room is step one of McSkidy's offensive: **casing the joint.**

You're running McSkidy's recon. Let's map the grid.

### 📋 Prerequisites

- Basic Linux command line (running commands, reading output)
- A rough idea of what a port is. You don't need to be an expert; everything is explained as we go

### 🎯 Learning Objectives

By the end of this room, you'll be able to:

- Run a basic TCP port scan with `nmap` and interpret the results
- Use `-p-` to scan all 65535 TCP ports
- Detect service names and version strings with `-sV`
- Grab a raw service banner using netcat (`nc`)
- Run a UDP scan with `nmap -sU` and understand why it behaves differently
- Perform a port knock sequence to open a gated TCP port

### 🖥️ Connecting to the Machine

Before moving forward, review the questions on the connection card below:

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/2efda3f0-a183-4bed-9f12-a69d616caedf" />

1. Start your target with the **Start Lab Machine** button. It needs about **2 minutes** to fully boot.
2. Start your **AttackBox** with the **Start AttackBox** button. It starts in split view. If you cannot see it, click **Show Split View** at the top of the page.

---

## Task 2 | A Knock before Christmas

**Port scanning** is the art of finding out which doors on a target machine are open and what is listening behind them. Think of it as an apartment building: you knock on each door, and if you get an answer, someone is home, i.e. the port is open.

[**Nmap**](https://nmap.org/) (Network Mapper) is the industry-standard tool for this. It sends packets to each port and watches for responses that indicate whether a port is **open**, **closed**, or **filtered**.

When McSkidy cases a target she works methodically: default scan first, then dig into what she finds. That is the workflow followed here.

| Step | Goal | Tool / Command |
| :-: | :--- | :--- |
| 1 | Default TCP scan, then all ports | `nmap`, `nmap -p-` |
| 2 | Read the dashboard on port 80 | Browser / `curl` |
| 3 | Version detection on port 8080 | `nmap -sV -p 8080` |
| 4 | Banner grab port 3000 | `nc` |
| 5 | UDP scan of port 40311 | `sudo nmap -sUVC -p 40311` |
| 6 | Port knock to open 1225 | `nmap -Pn -n -p` (x3) |
| 7 | Connect to the control channel | `nc` on port 1225 |

### 🔍 Step 1: The Default TCP Scan

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/fb379112-a21a-4370-bee1-a0a044e1236d" />

Start with a basic scan against the power grid server:

```bash
nmap Machine_IP
```

By default, Nmap scans the **1000 most commonly used TCP ports**. It is a sensible starting point, because most services live in well-known ranges. The output gives a table of open ports and Nmap's best guess at the service behind each one.

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/22ffd900-91f2-44b9-b332-42d3bf832b84" />

You should see **four open ports**:

```bash
root@ip-10-80-95-82:~# nmap 10.114.128.232
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-07-16 11:46 UTC
Nmap scan report for 10.114.128.232.eu-west-1.compute.internal (10.114.128.232)
Host is up (0.00012s latency).
Not shown: 996 closed tcp ports (reset)
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
3000/tcp open  ppp
8080/tcp open  http-proxy
```

> [!NOTE]
> The third column is Nmap's *guess* based on well-known port assignments. It is not always accurate, and it tells you nothing about software versions. Both are fixed shortly.

**What about the other 64,535 ports?** The default scan doesn't touch them. To cover every possible TCP port, add `-p-`. It takes longer, but it is the only way to catch services hiding on unusual ports:

```bash
nmap -p- 10.114.128.232
```

```bash
root@ip-10-80-95-82:~# nmap -p- 10.114.128.232
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-07-16 11:46 UTC
Nmap scan report for 10.114.128.232.eu-west-1.compute.internal (10.114.128.232)
Host is up (0.00012s latency).
Not shown: 65530 closed tcp ports (reset)
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
1225/tcp filtered slinkysearch
3000/tcp open  ppp
8080/tcp open  http-proxy
```

> [!IMPORTANT]
> Notice that port **1225** appears as **filtered**. It exists, but it is gated behind a firewall rule. **That is the control channel.** We'll get to it.

| Port | State | Service (Nmap's guess) |
| :-: | :--- | :--- |
| 22/tcp | open | ssh |
| 80/tcp | open | http |
| 1225/tcp | **filtered** | slinkysearch |
| 3000/tcp | open | ppp |
| 8080/tcp | open | http-proxy |

### 🌐 Step 2: Reading the Power Grid Operations Dashboard (Port 80)

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/c4eb5e05-d005-4489-8da9-6446367c544e" />

Open a browser to `http://10.114.128.232`, or use `curl` from the terminal:

```bash
curl http://10.114.128.232
```

This is the **Power Grid Operations Dashboard**, the grid's own internal status page, now tampered with by the GET Bandits. Reading web interfaces is a habit worth building: services routinely expose information in their UI that helps you understand the broader system.

The Bandits left something behind. If you are using a browser, right-click the page and choose **View Source**.

<img width="2150" height="1186" alt="image" src="https://github.com/user-attachments/assets/3f04e3b6-dd3d-452f-afef-e7629e316805" />

<img width="2150" height="812" alt="image" src="https://github.com/user-attachments/assets/39bff2ab-7865-43df-96f7-54e9b8a1c547" />

The dashboard contains a notice that reads:

> *"grid relay still broadcasting on UDP 40311, kill it later"*

That is the hint we need: a **UDP** service is broadcasting on port **40311**. We'll come back to scan it once we've finished on TCP.

### 🏷️ Step 3: Service and Version Detection on Port 8080

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/898a9c2d-f11b-4bfb-929f-55a443a3b755" />

Nmap's default scan tells you a port is open. It doesn't tell you **what is actually running** there or **which version**. That is where `-sV` comes in. It asks Nmap to probe each port more aggressively and return a real service name and version string. In the apartment analogy, when someone answers your first knock, you can now ask them who lives there.

Run a targeted version scan on port 8080 (`-p 8080` limits the scan to just that port):

```bash
nmap -sV -p 8080 10.114.128.232
```

```bash
root@ip-10-80-95-82:~# nmap -sV -p 8080 10.114.128.232
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-07-16 11:46 UTC
Nmap scan report for 10.114.128.232.eu-west-1.compute.internal (10.114.128.232)
Host is up (0.00012s latency).
PORT     STATE SERVICE    VERSION
8080/tcp open  http-proxy GridManager/1.6.1
```

The output now shows a version string:

```
8080/tcp  open  http  GridManager 1.6.1
```

This is **GridManager**, the grid's own management software, still running an old version. That version number matters. A penetration tester immediately checks vulnerability databases such as the [NVD](https://nvd.nist.gov/) or [CVE](https://www.cve.org/) list: *is there a CVE for GridManager 1.6.1?* Spotting outdated software is often exactly how attackers find a weak point, and it is how defenders know what to patch first.

### 📜 Step 4: Banner Grabbing Port 3000 with Netcat

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/923b869b-e308-4939-adc9-1e03f28eabee" />

Version detection with `-sV` works by sending standardised probes. **Banner grabbing** is the raw alternative: you connect directly to a port and read whatever the service sends back the moment you connect. In the apartment analogy, instead of someone just saying *"Yes, who is this?"* after you knock, they say *"This is John, who is this?"*.

Some services are chatty and hand over useful information immediately, including flags. Use [`nc` (netcat)](https://en.wikipedia.org/wiki/Netcat) to connect to port 3000:

```bash
nc 10.114.128.232 3000
```

Techo's daemon responds with its banner. Read it carefully: it contains a **flag** in the greeting message, a piece of Techo's own comms infrastructure leaking data it shouldn't.

> [!TIP]
> Press `Ctrl + C` to close the connection once you have the flag.

### 📡 Step 5: UDP Scanning the Grid Relay Beacon (Port 40311)

<img width="1800" height="1050" alt="image" src="https://github.com/user-attachments/assets/1af1ecda-60c2-43df-9971-2b9d39f67502" />

Everything so far has been TCP. [**UDP**](https://en.wikipedia.org/wiki/User_Datagram_Protocol) (User Datagram Protocol) works differently: it is **connectionless**, so there is no handshake. When Nmap sends a UDP probe and gets no reply, it can't tell whether the port is open and silent or simply not there. So UDP scanning is slower and the results are less definitive than TCP.

To send raw UDP probes you need elevated privileges. Scan the specific port the dashboard pointed to:

```bash
sudo nmap -sUVC -p 40311 10.114.128.232
```

| Flag letter | Meaning |
| :-: | :--- |
| `U` | Puts nmap into **UDP** mode |
| `V` | Starts service **versioning** |
| `C` | Runs the default **scripts** to aid in fingerprinting the service |

```bash
root@ip-10-80-95-82:~# nmap -sUVC -p 40311 10.114.128.232
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-07-16 11:57 UTC
Nmap scan report for 10.114.128.232.eu-west-1.compute.internal (10.114.128.232)
Host is up (0.00034s latency).

PORT      STATE SERVICE VERSION
40311/udp open  unknown
| fingerprint-strings: 
|   DNSStatusRequest, DNSVersionBindReq, NBTStat, ONCRPC_CALL, RPCCheck: 
|     **** GRID RELAY BEACON **** 
|     Wareville Power-Grid Relay Frequency 40311
|     have found the grid relay broadcast!
|     control channel is locked down.
```

When the Grid Relay Beacon responds, Nmap shows the port as open and includes the service's response in the output. That response contains the **port-knock sequence**, three port numbers in a specific order. Write them down. It also tells you which port opens if you knock correctly.

### 🚪 Step 6: Port Knocking to Open Port 1225

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/d5d06bbd-a79b-41d4-bbaf-7a9e3656d391" />

[**Port knocking**](https://en.wikipedia.org/wiki/Port_knocking) is a firewall technique where a specific sequence of connection attempts to closed ports triggers a firewall rule that temporarily opens a new port. The firewall daemon watches silently for the pattern. When it sees the right ports hit in the right order, it opens the gated port **for your IP address only**. Think of an apartment where the owner won't reply unless you've knocked on three other doors in the correct succession.

The Grid Relay Beacon gave you the sequence: **24, 12, 2026**. Knock on those ports, in exactly that order:

```bash
nmap -Pn -n -p 24 10.114.128.232 && nmap -Pn -n -p 12 10.114.128.232 && nmap -Pn -n -p 2026 10.114.128.232
```

| Part | Why it matters |
| :--- | :--- |
| `&&` | Runs each command strictly in order. The knock daemon expects the ports in the right sequence. Out of order, the knock fails and port 1225 stays shut. |
| `-Pn` | Skips host discovery. |
| `-n` | Skips DNS resolution. |

> [!IMPORTANT]
> `-Pn` and `-n` matter more than they look. They let each scan complete almost instantly instead of pausing on a slow lookup. The knock daemon expects the full sequence within a **tight time window**. If your scans are slow, the sequence can time out before the last knock lands and the whole thing fails.

### 🔓 Step 7: Connecting to Port 1225, the Way In

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/9839a6a9-bee8-44ca-8a95-dd02140531b3" />

After a successful knock, port 1225/tcp opens for your IP. Verify it:

```bash
nmap -p 1225 10.114.128.232
```

You should see `1225/tcp open`. Now connect with netcat:

```bash
nc 10.114.128.232 1225
```

```bash
root@ip-10-80-95-82:~# nc 10.114.128.232 1225
+--------------------------------------------------+
|    *** TECHO'S RELAY UNLOCKED - ACCESS OK ***    |
|                                                  |
|   You found the way in.                          |
|   Techo did not expect anyone left               |
|   in town to come knocking.                      |
|                                                  |
|   Here is your proof of access:                  |
```

This is Techo's control channel into the power grid, the hidden port they use to maintain their grip on the system. You've found the way in, and the service confirms it with the final flag.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | How many TCP ports were open on the initial nmap scan? | `4` |
| 2 | What version string does the service on port 8080 report? | `1.6.1` |
| 3 | What flag does the Techo-relay service on port 3000 reveal in its banner? | `THM{b4nd1t_c0mms_l3ak3d}` |
| 4 | What is the port-knock sequence broadcast by the Techo-relay on UDP 40311? | `24,12,2026` |
| 5 | Which TCP port opens after a successful knock? | `1225` |
| 6 | What is the final flag from the uncovered service? | `THM{f0und_th3_w4y_1n}` |

**📸 Screenshots for each question:**

#### Q1. How many TCP ports were open on the initial nmap scan?

<img width="1871" height="723" alt="image" src="https://github.com/user-attachments/assets/981465fa-7a11-4dbf-95ed-40bba4d9a8b0" />

**Answer:** `4`

#### Q2. What version string does the service on port 8080 report?

**Answer:** `1.6.1`

#### Q3. What flag does the Techo-relay service on port 3000 reveal in its banner?

**Answer:** `THM{b4nd1t_c0mms_l3ak3d}`

#### Q4. What is the port-knock sequence broadcast by the Techo-relay on UDP 40311?

<img width="1905" height="782" alt="image" src="https://github.com/user-attachments/assets/031fa643-216d-4864-8b40-cc18d9bf92c2" />

**Answer:** `24,12,2026`

#### Q5. Which TCP port opens after a successful knock?

<img width="1355" height="516" alt="image" src="https://github.com/user-attachments/assets/c41262ea-9c08-4821-9a6a-17e70d8a1d10" />

**Answer:** `1225`

#### Q6. What is the final flag from the uncovered service?

<img width="1401" height="490" alt="image" src="https://github.com/user-attachments/assets/3dbf1161-c7f4-4b64-8a88-f8bafe0c8e99" />

**Answer:** `THM{f0und_th3_w4y_1n}`

### 🧾 Summary of the Attack Path

| Stage | What we did | Result |
| :--- | :--- | :--- |
| Default scan | `nmap` | 4 open ports: 22, 80, 3000, 8080 |
| Full scan | `nmap -p-` | Found filtered port **1225** (the control channel) |
| Web recon | View Source on port 80 | Hint about **UDP 40311** |
| Version scan | `nmap -sV -p 8080` | GridManager **1.6.1** (outdated) |
| Banner grab | `nc` on port 3000 | Flag leaked in the greeting |
| UDP scan | `sudo nmap -sUVC -p 40311` | Knock sequence **24, 12, 2026** |
| Port knock | Three ordered `nmap -Pn -n` scans | Port **1225** opened |
| Connect | `nc` on port 1225 | Final flag |

---

## 🔖 Quick Reference

| Goal | Command |
| :--- | :--- |
| Default scan (top 1000 TCP ports) | `nmap <ip>` |
| Scan all 65535 TCP ports | `nmap -p- <ip>` |
| Scan one specific port | `nmap -p <port> <ip>` |
| Detect service and version | `nmap -sV -p <port> <ip>` |
| UDP scan with versioning and default scripts | `sudo nmap -sUVC -p <port> <ip>` |
| Skip host discovery / skip DNS | `-Pn` / `-n` |
| Grab a raw banner | `nc <ip> <port>` |
| Port knock in order | `nmap -Pn -n -p A <ip> && nmap -Pn -n -p B <ip> && nmap -Pn -n -p C <ip>` |
| Read a web page from the terminal | `curl http://<ip>` |

---

## 📚 References

### 🔧 Tools

| Tool | Link |
| :--- | :--- |
| Nmap | [nmap.org](https://nmap.org/) |
| Nmap reference guide (man page) | [nmap.org/book/man.html](https://nmap.org/book/man.html) |
| Nmap port scanning techniques | [nmap.org/book/man-port-scanning-techniques.html](https://nmap.org/book/man-port-scanning-techniques.html) |
| Netcat | [Wikipedia](https://en.wikipedia.org/wiki/Netcat) |

### 🧠 Concepts

| Topic | Link |
| :--- | :--- |
| List of TCP and UDP port numbers | [Wikipedia](https://en.wikipedia.org/wiki/List_of_TCP_and_UDP_port_numbers) |
| User Datagram Protocol (UDP) | [Wikipedia](https://en.wikipedia.org/wiki/User_Datagram_Protocol) |
| Port knocking | [Wikipedia](https://en.wikipedia.org/wiki/Port_knocking) |
| Firewall | [Wikipedia](https://en.wikipedia.org/wiki/Firewall_(computing))  |
| CVE program | [cve.org](https://www.cve.org/) |
| National Vulnerability Database | [nvd.nist.gov](https://nvd.nist.gov/) |
| MITRE ATT&CK: Network Service Discovery (T1046) | [attack.mitre.org](https://attack.mitre.org/techniques/T1046/) |
