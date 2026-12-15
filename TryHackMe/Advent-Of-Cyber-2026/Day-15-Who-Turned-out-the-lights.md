# Who Turned Out the Lights? | AoC 2026 | Day 15 | TryHackMe

<img width="1920" height="661" alt="image" src="https://github.com/user-attachments/assets/f8a13774-125d-4ba8-9098-179d98e1f756" />

🔗 **Room:** https://tryhackme.com/room/networktrafficanalysis-aoc2026-f9nsphgbrg

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 15 |
| **Tool Used** | Wireshark |
| **Skills** | Packet analysis, display filters, Follow Stream, spotting attacker signatures |

---

## 📑 Table of Contents

1. [Task 1 | Introduction](#task-1--introduction)
2. [Task 2 | What is Network Traffic](#task-2--what-is-network-traffic)
3. [Task 3 | Getting Started with Wireshark](#task-3--getting-started-with-wireshark)
4. [Task 4 | Practical: Catching the GET Bandits](#task-4--practical-catching-the-get-bandits)
5. [Task 5 | Conclusion](#task-5--conclusion)

---

## Task 1 | Introduction

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/5b3d1f8e-7b66-418f-a331-6a075ed36c28" />

The lights are out across Wareville. From her window, McSkidy can see the whole town gone dark: every house, the Gazette, the harbour, all of it. Only one building still glows, her own SOC hall, humming along on a generator with a fuel gauge she does not want to look at too closely.

The GET Bandits cut the power. They think the dark hides them. It does not.

Just before the town went black, McSkidy's SOC did one last useful thing: **it recorded.** Every message that crossed the network in those final minutes was saved to a file, a packet capture, sitting on the desktop in front of her right now.

> *"If I can read what they sent, I can find out where they're hiding."*

Taped to the side of her monitor is a coffee-stained sticky note she scribbled during training: `http`, `"follow the stream"`. Two lines that mean nothing to her yet. She almost bins it. Almost. That grubby note is exactly what she is about to need.

Our job is to sit next to McSkidy, open that capture, work out how the GET Bandits switched off the town, and follow the trail back to wherever they are operating from. Everything happens in **Wireshark**, a graphical tool. No command line, no scripting, just clicking, filtering, and reading.

### 🎯 Learning Objectives

By the end of this room, we will be able to:

- Explain what a packet is and what a packet capture actually contains
- Open a capture in Wireshark and read the packet list
- Use a display filter to cut a busy capture down to only the traffic that matters
- Follow a single conversation to read exactly what was sent, including login credentials the moment Wireshark decodes them for us
- Spot an attacker's signature repeated across many packets

### 📋 Prerequisites

No prior networking knowledge or command line experience is needed. The earlier Week 3 room on how defenders watch a network is helpful background but not required.

### 🖥️ Connecting to the Machine

Before moving forward, review the questions in the connection card shown below:

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/ce78bc0f-4f66-4f45-8d10-18811aa78c64" />

Once the desktop loads, an `artefacts` folder is waiting with two files:

- `training.pcapng` (for practice)
- `blackout.pcapng` (the real case)

---

## Task 2 | What is Network Traffic

Network traffic is just computers sending each other messages. Once we can picture that clearly, everything Wireshark shows us makes sense.

### 📦 Packets: the Envelopes of the Internet

Every time one computer sends data to another, that data is broken up and wrapped into small chunks called **packets**. Think of a packet as an envelope: it has a "from" address, a "to" address, and a small amount of content inside. A single web page may be split across dozens or hundreds of packets, each sent separately and reassembled at the other end.

> [!IMPORTANT]
> An attacker cannot send a command without it showing up as one or more packets. If the GET Bandits told the Power Grid to switch off, that instruction physically travelled across the network, and it is sitting in McSkidy's capture right now.

### 🏠 IP Addresses: the "From" and "To"

Every device on a network has an **IP address**, a set of numbers that acts like a postal address, for example `10.87.45.2`. Each packet carries a **source IP** (who sent it) and a **destination IP** (who it was sent to).

If we know the Power Grid control system's IP, and we know the GET Bandits' packets are all going to that address, we already have half our case built before reading a single word of what they sent.

### 🗣️ Protocols: the Language Being Spoken

Computers agree on a shared language first, called a **protocol**. These are the ones we meet in this room:

| Protocol | What it is used for |
| :--- | :--- |
| **HTTP** | Loading web pages and talking to web-based control panels |
| **DNS** | Turning a name like `vaulthaxors.thm` into an IP address, the network's phone book |
| **TCP** | The underlying connection that carries HTTP (and much else) reliably from one end to the other |

Every packet in a capture is tagged with its protocol, and Wireshark shows that tag directly. If a packet is HTTP, it is almost certainly a web request or response, which is exactly what we expect from the GET Bandits against a web-based control panel.

<img width="600" height="384" alt="image" src="https://github.com/user-attachments/assets/e84e6c0c-3f20-4111-a0d2-387a342e7d40" />

### 🎥 Packet Captures: the Recording

A packet capture, often called a **PCAP**, stores every packet that crossed a network during a given window of time, in the exact order it arrived. It is the closest thing a defender has to CCTV footage for a network. Nothing is summarised or interpreted; it is a raw recording.

McSkidy's SOC was quietly writing every packet crossing the Wareville network to a file in the moments before the blackout. We do not need to guess what the GET Bandits did, we can read it directly.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What do we call a single "envelope" of data sent across a network? | `packet` |
| 2 | What piece of information acts like the "from" and "to" address on that envelope? | `IP address` |
| 3 | What is the name for a saved recording of network traffic? (Four-letter term) | `pcap` |

---

## Task 3 | Getting Started with Wireshark

### 🦈 Introduction to Wireshark

Wireshark is a free tool that opens a packet capture and lays out every packet in a readable list. It looks intimidating at first, with rows of numbers and unfamiliar words, but we only need a handful of ideas, and we will practise them on a small, harmless file before going near the blackout.

### 📂 Opening the Training Capture

Double-click `training.pcapng` inside the `artefacts` folder. Wireshark opens with a screen split into three sections:

| Pane | Location | Purpose |
| :--- | :--- | :--- |
| **Packet list** | Top | One row per packet. Where we spend almost all our time |
| **Packet details** | Bottom-left | Everything Wireshark knows about the selected packet |
| **Packet bytes** | Bottom-right | Raw data behind the packet. Safe to ignore in this room |

A working SOC analyst spends most of a shift in that top pane, scrolling, filtering, and clicking, and only opens the packet details pane when a single packet needs a closer look.

Click any row in the packet list. The details pane fills with a stack of labelled sections, one for each layer the packet is made of. We do not need to open them yet, just know they are there.

<img width="1917" height="1031" alt="image" src="https://github.com/user-attachments/assets/8baac547-32f0-483f-a4ce-643685e3ab7c" />

### 📊 Reading the Packet List

| Column | What it tells us |
| :--- | :--- |
| **No.** | The packet's position in the capture |
| **Time** | When it was captured, relative to the start |
| **Source** | The IP address that sent the packet |
| **Destination** | The IP address the packet was sent to |
| **Protocol** | What language the packet is speaking, e.g. HTTP or DNS |
| **Info** | A short, human-readable summary of what the packet is doing |

To find which computer a piece of traffic was sent to, look at **Destination**. To see what kind of traffic it is without reading a byte, look at **Protocol**; Wireshark has already done that work.

### 🔍 Filtering Out the Noise

A real capture can contain thousands of packets, almost all irrelevant. The **display filter bar**, the text box just above the packet list, fixes that. Type:

```
http
```

Press Enter. The bar turns **green** to confirm the filter is valid, and the list shrinks to only HTTP traffic (web requests and responses). Everything else is still in the file, just hidden. This is the first line on McSkidy's sticky note.

Every protocol Wireshark recognises works as a filter the same way: type something in, press Enter, and the list narrows to match.

### 🧵 Reading a Full Conversation (Follow Stream)

A single packet is only a fragment. A request and its reply usually arrive as separate packets, sometimes several each. To read the whole exchange as text, use **Follow Stream**.

With the `http` filter applied:

1. Right-click any request in the list
2. Choose **Follow > HTTP Stream**
3. A new window shows the whole conversation reassembled in plain text

Try it on the first HTTP request in `training.pcapng`. Somewhere in the response, wrapped in a `<title>` tag, is the name of the page.

<img width="1919" height="1032" alt="image" src="https://github.com/user-attachments/assets/aefb2240-e3e5-4d6e-af4e-aa4570b84d6f" />

### 🕵️ A Header Worth Knowing: `User-Agent`

Every request carries a short line called the `User-Agent`, which identifies what program sent it. A normal browser sends something like:

```
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
```

Attackers do not always imitate a real browser, and sometimes leave a distinctive one behind by accident.

> [!TIP]
> Glance at the `User-Agent` on any request that looks out of place. It can be the easiest way to tell one visitor's traffic apart from everyone else's.

### 🔑 Reading Login Details in the Packet Details Pane

Not every login sends its password as a plain form. Some send it inside a request header called **Authorization**. The town portal has a staff login page behind one of these, a good place to practise.

Filter for requests going to `/login`:

```
http.request.uri == "/login"
```

We see two requests: one is rejected, the next gets through. Click the one that succeeded, then in the packet details pane:

1. Find **Hypertext Transfer Protocol** and expand it
2. Inside, find **Authorization** and expand that too

<img width="1919" height="1030" alt="image" src="https://github.com/user-attachments/assets/bb868e2f-ee65-4120-a593-14584612c646" />

A line called **Credentials** appears underneath. The data actually sent in that header is a jumbled-looking string called **base64**.

> [!NOTE]
> Base64 is **not encryption**. It is just a different way of writing text so it can travel safely inside things like web headers. Turning it back into normal text needs no password and no key, and Wireshark does that step for us the moment we expand the Authorization line.

This is the exact technique we use on the GET Bandits' traffic in the next task.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Which display filter shows only web (website) traffic? | `http` |
| 2 | In the packet list, which column tells us which computer a packet was sent to? | `Destination` |
| 3 | Using Follow HTTP Stream on the training file, what single word appears in the page title? | `welcome` |
| 4 | The staff login page rejects one request and accepts the next. What credentials does the accepted request use to log in? | `townhall:gingerbread` |

**Q4 evidence:**

<img width="1920" height="991" alt="image" src="https://github.com/user-attachments/assets/941cbb2b-3102-44ad-8afc-9bde4b863804" />

---

## Task 4 | Practical: Catching the GET Bandits

### 🔦 Investigate the Blackout

We know what a packet is, how to filter, and how to follow a stream. Now we point all of that at the capture from the night the lights went out.

### 📼 The Last Thing McSkidy's SOC Recorded

This is the file the SOC saved in the final minutes before the generator took over, the one McSkidy has not had time to open properly. Somewhere inside it, among ordinary traffic, are the exact messages the GET Bandits sent to switch off the town, and the trail back to where they are sending instructions from.

### 🛠️ Same Tools, New Case

Nothing about this file is different from the one we practised on: same three panes, same filter bar, same Follow Stream. Only the contents have changed.

Open `blackout.pcapng` inside the `artefacts` folder and find what the bandits did not think anyone would ever read.

### ✅ Questions and Answers

#### Q1. What User-Agent is the attacker using on their requests?

<img width="1866" height="808" alt="image" src="https://github.com/user-attachments/assets/ba0afb22-d800-4e53-8032-88a6307d786c" />

**Answer:** `GET-Bandits/1.0`

#### Q2. What page did the attacker request to cut the power?

<img width="1337" height="546" alt="image" src="https://github.com/user-attachments/assets/dd9a4e28-0974-48c6-92be-9baa47665e10" />

**Answer:** `/admin/blackout`

#### Q3. What credentials did the attacker use to log into the Wareville Power Grid admin page?

<img width="1399" height="800" alt="image" src="https://github.com/user-attachments/assets/5227fca5-bf2a-48f7-a569-c2a39e42bcdc" />

**Answer:** `gridops:black0ut`

#### Q4. Following the streams, what flag did you find?

<img width="1238" height="631" alt="image" src="https://github.com/user-attachments/assets/236f82d5-e425-47ec-b161-f1fdcf9a43ea" />

**Answer:** `THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}`

### 🧾 Summary of Findings

| Finding | Value |
| :--- | :--- |
| Attacker User-Agent | `GET-Bandits/1.0` |
| Page used to cut power | `/admin/blackout` |
| Stolen/used credentials | `gridops:black0ut` |
| Flag | `THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}` |

---

## Task 5 | Conclusion

We opened a real packet capture, filtered out the noise, followed a conversation from start to finish, and used one repeated signature to spot an attacker hiding in plain sight. That is the same core workflow a SOC analyst uses on their first day and on their thousandth.

### 🧠 What We Can Now Do

- Explain what a packet, an IP address, and a packet capture are
- Open a capture in Wireshark and read the packet list
- Filter a busy capture down to the traffic that matters
- Follow a stream to read a full conversation in plain text
- Read a decoded Authorization header without needing to decode anything ourselves
- Spot a repeated signature shared across an attacker's traffic

### 🔖 Quick Reference

| Goal | Filter / Action |
| :--- | :--- |
| Show only web traffic | `http` |
| Find login requests | `http.request.uri == "/login"` |
| Read a full conversation | Right-click > **Follow > HTTP Stream** |
| Read decoded credentials | Packet details > HTTP > **Authorization** > Credentials |
| Identify the sender program | Check the `User-Agent` header |

Back in Wareville, McSkidy has what she needs. The repeated signature in the GET Bandits' traffic is now unmistakable, and on her one working monitor, the Power Grid's status finally flickers from red toward green. The lights are not back on yet, but for the first time since the blackout began, she has a lead she can act on.
