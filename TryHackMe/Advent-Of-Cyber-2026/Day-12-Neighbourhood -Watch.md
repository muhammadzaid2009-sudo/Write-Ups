# 🏘️🔦 Neighbourhood Watch

**Advent of Cyber 2026 · Day 13 · TryHackMe**

![Neighbourhood Watch room banner](https://github.com/user-attachments/assets/0a553bbb-8276-4ee7-8dca-416619c6ce32)

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 13) |
| **Room** | https://tryhackme.com/room/socfundamentals-aoc2026-ta70kvk9k1 |
| **Category** | Blue Team · SOC fundamentals · SIEM · Alert triage |
| **Tools** | Web browser (Wareville Watch site, no VM needed) |
| **Tasks covered** | Task 1 (The Town Goes Dark), Task 2 (How SIEM Works), Task 3 (From Event to Alert), Task 4 (Investigating the Blackout), Task 5 (From Lead to Hand-off) |

## 📖 Overview

![McSkidy's SOC stays online](https://github.com/user-attachments/assets/ddffc59f-09cf-4863-88a2-4e5190213ab8)

The lights flicker once, twice, then Wareville disappears into darkness.

McSkidy's **Security Operations Centre (SOC)** stays online on its backup generator. On her screens the bank, hospital and school have all stopped reporting, while the Grid Training Centre shows a single alert.

She cannot walk to every computer in town, and she does not need to, because every device, application and security tool keeps records of what it does. The SOC brings those records together in one place, where a single analyst can watch the whole town from one desk.

![SOC overview](https://github.com/user-attachments/assets/95d6a18a-7720-4f20-b69c-0fff080056a2)

### 🎯 Learning objectives

- Explain what a **Security Operations Centre (SOC)** does.
- Describe how a **SIEM** collects logs from across a network and turns them into alerts.
- Recognise **host** and **network** log sources.
- Describe the difference between an **event**, a **log**, an **alert** and an **incident**.
- Identify the **source** and **destination** in a simple network record.
- Weigh an alert against its **supporting context**.
- Decide when suspicious activity should be **escalated**, and write a clear **hand-off**.

> [!NOTE]
> This is a beginner room. No prior experience or virtual machine is needed. Everything runs in the **Wareville Watch** site in the browser, and McSkidy walks you through each step.

![Wareville Watch](https://github.com/user-attachments/assets/507112c6-4841-48e9-8ab4-0f1868bc7592)

### 🧭 Patrol at a glance

```mermaid
flowchart LR
    A["🌃 Task 1<br/>Read a normal<br/>network record"] --> B["🧰 Task 2<br/>Learn how a SIEM<br/>collects and alerts"]
    B --> C["✅ Task 3<br/>Close an expected<br/>alert with a reason"]
    C --> D["🔎 Task 4<br/>Investigate the<br/>grid controller"]
    D --> E["📝 Task 5<br/>Write the hand-off"]
    E --> F["🚩 Case closed<br/>Flag"]
```

## 🌐 Task 1 · The Town Goes Dark

### Watching the network

A network connects devices so they can exchange information. Every time one device talks to another, the record has two ends we care about:

| Term | Meaning |
|---|---|
| **Source** | Where the activity started |
| **Destination** | Where it was going |

Open **Wareville Watch** and select **Begin the patrol** to see the first record:

```text
Time:         08:02
Source:       SCHOOL-LAPTOP-03
Destination:  school.wareville.local
Action:       Allowed
```

In plain English: at 08:02 the laptop `SCHOOL-LAPTOP-03` connected to the school website, and the connection was **allowed**. The **Action** field is the decision made by whatever sat in the connection's path, here a **firewall** that checked the connection against its rules and let it through. A connection stopped by a firewall rule would show **Blocked** instead.

This looks like normal activity. Once we know what normal looks like, an odd record later in the night will stand out.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | Which device started the normal connection? | `SCHOOL-LAPTOP-03` |
| 2 | Where was the connection going? | `school.wareville.local` |

## 🧰 Task 2 · How SIEM Works

![How a SIEM collects logs](https://github.com/user-attachments/assets/5dc76e16-3820-4e67-94ed-6a00ab286753)

### Logs are everywhere

Every device in Wareville keeps a record of what it does. A laptop notes who signed in, a server notes which files were opened, and the town's network kit notes which connections were made.

- An **event** is a single thing that happened on a device or network, such as a login, a file being opened or a connection being made.
- A **log** is a stored record of one or more events.

On their own, these logs are scattered across hundreds of devices, and there are far more than anyone could read by hand. That is the problem a SIEM solves.

### Where logs come from

A good SOC watches both kinds of source:

| Source type | What it is | Examples | What it tells us |
|---|---|---|---|
| **Host sources** | The devices themselves: laptops, workstations, servers | `SCHOOL-LAPTOP-03` recording a sign-in, `BANK-SERVER-01` recording a file access | What happened **on** a machine |
| **Network sources** | Systems between devices that watch the traffic passing through: firewalls, proxies, **DNS** servers | `TOWN-DNS-01` recording which addresses were looked up | What **travelled between** machines |

Together they give a fuller picture than either could alone.

### Collecting the logs

Reading each device one by one would defeat the point of a SOC, so the logs are brought to the analyst. A small **agent or forwarder** on each device sends its logs to one central platform: a **Security Information and Event Management (SIEM)** system.

The Wareville Watch network view shows this: every device sends its records inward to the SIEM in the middle, and the SIEM lines them up in one common format and stores them together so they can be compared. This step is called **log collection**, or **ingestion**.

### Turning logs into alerts

Once the logs sit in one place, the SIEM **correlates** them and runs **detection rules** across them. A rule describes activity worth a person's attention, such as a sensitive system being accessed, sign-ins failing over and over, or a device reaching out to a destination it should not. When a rule matches, the SIEM raises an **alert**.

```mermaid
flowchart LR
    A["💻 Host logs<br/>laptops, servers"] --> S
    B["🌐 Network logs<br/>firewall, proxy, DNS"] --> S
    S["🧠 SIEM<br/>collect, normalise, correlate"] --> R["📏 Detection rules"]
    R --> AL["🚨 Alert"]
    AL --> AN["🕵️ Analyst investigates"]
    AN --> I["🔥 Incident<br/>(only if confirmed)"]
```

### 📚 The vocabulary

| Term | Definition |
|---|---|
| **Event** | A single thing that happened on a device or network |
| **Log** | A stored record of one or more events |
| **Alert** | A signal that a rule has flagged selected activity for a person to check |
| **Incident** | A security problem that has been **confirmed** and needs handling |

> [!IMPORTANT]
> The order matters. Activity happens as **events**, a rule can promote selected events into an **alert**, and only **investigation** can turn an alert into a confirmed **incident**. An alert is always a **question**, never a verdict.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | What is the platform that collects logs from across the network and applies detection rules to them? | `SIEM` |
| 2 | Logs that come from a device itself, such as a laptop or server, are which kind of log source? | `Host Sources` |
| 3 | What does a SIEM apply to the collected logs to decide what needs a person's attention? | `detection rules` |
| 4 | What do we call a stored record of one or more events? | `log` |

## 🚨 Task 3 · From Event to Alert

The SIEM is collecting records and raising alerts, so let's work one. One alert can be based on a single event or on a pattern across several, and either way it is a question, not a verdict.

![From event to alert to incident](https://github.com/user-attachments/assets/c02679c0-13fd-4eec-b7f1-c03c57632b0a)

Each stage is narrower than the one before it, and something has to justify the step up. A **detection rule** turns an event into an alert, and an **analyst** turns an alert into either an incident or a closed case.

### The generator alert

The alert queue shows a warning about McSkidy's generator:

```log
Time:         08:05
Source:       MCSKIDY-SOC
Destination:  HOUSE-GENERATOR
Alert:        Generator controller accessed
```

On its own, "Generator controller accessed" sounds alarming. Before reacting, McSkidy checks the one thing that can turn a frightening title into a routine one: the **maintenance schedule**.

```log
Daily generator status check: 08:05
```

The time, the source and the destination all match the planned check. The event is real and the rule was right to flag it, but the context shows **expected activity**. McSkidy closes the alert and records **why** she closed it, which is exactly what the next shift needs to see.

> [!TIP]
> Closing an alert with a stated reason is a result in its own right, not a failure to find something. The answer was in the **maintenance schedule**, not the alert title.

In Wareville Watch, choose **Expected activity**. The next alert will not be so tidy: it concerns the Grid Training Centre and matches no schedule at all.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | Before any detection rule matches it, what do we call the single generator controller access at 08:05? | `event` |
| 2 | Which context showed that the generator alert was expected? | `maintenance schedule` |
| 3 | Does an alert alone confirm that an incident has happened? | `No` |

## 🔎 Task 4 · Investigating the Blackout

![Grid controller alert](https://github.com/user-attachments/assets/6add81b0-1e9e-4056-8343-d1e782ca9c63)

Wareville Watch now shows the alert that arrived as the town lost power:

```log
Alert:  Grid controller heartbeat lost
Asset:  GRID-TRAIN-01
Raised: 08:15
```

A **heartbeat** is a small, regular message that tells a monitoring system a device is still online. The missing heartbeat explains **why the alert appeared**, but not **what happened** to the controller.

### The timeline

Read each row from earliest to latest:

| Time | Source | Destination | Result |
| :--- | :--- | :--- | :--- |
| 08:11 | `GRID-TRAIN-01` | `updates.wareville.local` | Allowed |
| 08:12 | `TBFC-LAPTOP-07` | `GRID-TRAIN-01` | Test account sign-in |
| 08:13 | `GRID-TRAIN-01` | `10.10.24.19` | Allowed (**three connections**) |
| 08:14 | `GRID-TRAIN-01` | `soc.wareville.local` | Controller **stopped sending its heartbeat** |

Wareville Watch also lists the destinations the grid controller is **approved** to reach:

```text
updates.wareville.local
soc.wareville.local
```

### Working the timeline like an analyst

Compare each destination with the approved list, then look at what happened next.

| Row | Verdict | Why |
|---|---|---|
| **08:11** update to `updates.wareville.local` | ✅ Routine | The destination is on the approved list |
| **08:12** test account sign-in from `TBFC-LAPTOP-07` | ⚠️ Context only | A test account is used by admins for checks and rehearsals, so a sign-in around maintenance is expected. It does **not** show an unapproved action or who was at the laptop, so it tells us **where to look**, not what to conclude |
| **08:13** three connections to `10.10.24.19` | 🚩 **Suspicious** | A bare IP that is **not** on the approved list. No record ties it to either approved name, so we treat it as an **unapproved destination** |
| **08:14** heartbeat stops | 🚩 **Suspicious** | It followed the unapproved connections by one minute |

An unapproved destination contacted repeatedly and followed straight away by a lost heartbeat is the sequence that needs attention.

```mermaid
flowchart LR
    A["08:11<br/>Approved update<br/>✅ Routine"] --> B["08:12<br/>Test account sign-in<br/>⚠️ Context"]
    B --> C["08:13<br/>3x to 10.10.24.19<br/>🚩 Unapproved"]
    C --> D["08:14<br/>Heartbeat stops<br/>🚩 Follow-up"]
    D --> E["⬆️ Escalate<br/>for investigation"]
```

In Wareville Watch, **pin** the repeated connection to the unapproved destination and the heartbeat stopping immediately afterwards.

### Deciding what to do with the alert

| Option | Why it is / isn't right |
|---|---|
| Close the alert | ❌ Throws away a real lead |
| Declare a confirmed attack | ❌ Claims more than the evidence proves: the records show unusual activity, not who caused it or why |
| **Escalate for investigation** | ✅ The measured call |

Choose **Escalate for investigation** in Wareville Watch.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | Which destination was not approved for `GRID-TRAIN-01`? | `10.10.24.19` |
| 2 | What happened immediately after the repeated connections? | `The controller heartbeat stopped` |
| 3 | What should McSkidy do with the alert? | `Escalate for investigation` |

## 📝 Task 5 · From Lead to Hand-off

Escalating is not the end of McSkidy's job. Shifts change and cases pass between analysts, so the last thing she does is write a **hand-off**: a short note that lets the next person carry on without repeating her work.

A good hand-off keeps two things apart:

| | What it is | In the hand-off? |
|---|---|---|
| **Observation** | The evidence in front of us, stated plainly | ✅ Yes |
| **Conclusion** | Who did this and why | ❌ No, the evidence does not support it yet |

Naming an attacker we cannot prove would send the next analyst chasing the wrong lead, which is far harder to undo than saying nothing.

![Lead vs confirmed incident](https://github.com/user-attachments/assets/c0563fa2-e8a3-4696-ae86-2aba33e7da10)

### Lead vs confirmed incident

| We **can** show | We **cannot yet** show |
|---|---|
| An unapproved destination was contacted three times | Who made the connection |
| The heartbeat stopped straight afterwards | How they reached the controller |
| | What travelled across the connection |
| | Whether anything else was touched |

Until those questions are answered, this is a **strong lead and nothing more**.

### The hand-off note

McSkidy's note records three things:

```text
Affected asset:      GRID-TRAIN-01
Useful observation:  Contacted an unapproved destination three times
                     before its heartbeat stopped
Next action:         Escalate for further investigation
```

Assemble that note in Wareville Watch and submit it to finish the patrol. It does **not** claim this activity caused the wider Wareville blackout, because that cause is not established here. McSkidy has a lead rather than a final answer, and the next Blue Team lessons can follow it into network traffic, system logs and other evidence.

Once submitted, Wareville Watch closes the case and shows how the shift narrowed **thousands of collected records down to one escalated alert**. The flag appears alongside that summary.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | At this point, is the grid activity a confirmed incident, or still a lead to investigate? | `lead` |
| 2 | Should the hand-off name who caused the activity? | `No` |
| 3 | Complete the patrol in Wareville Watch. What is the flag revealed on the case-closed screen? | `THM{EV1DENCE_B4_CL41MS}` |

## 🔑 Key findings

| Finding | Detail |
|---|---|
| Normal baseline | `SCHOOL-LAPTOP-03` to `school.wareville.local`, allowed by the firewall |
| False alarm closed correctly | Generator access at 08:05 matched the maintenance schedule: **Expected activity** |
| Suspicious sequence | `GRID-TRAIN-01` made 3 connections to unapproved `10.10.24.19`, then its heartbeat stopped at 08:14 |
| Decision | **Escalate for investigation**, not close, not "confirmed attack" |
| Status | A **lead**, not a confirmed incident. Cause of the wider blackout is not established |

## 🛡️ How real SOCs work like this

- **Centralise the logs.** Forward host and network logs into one SIEM so one analyst can see the whole environment.
- **Know what normal looks like.** Baselines and approved-destination lists make odd records stand out.
- **Use context before reacting.** Maintenance schedules, change tickets and asset lists can turn a scary alert into a routine one.
- **Close with a reason.** A documented closure helps the next shift and the tuning of the rule.
- **Escalate on evidence, not hunches.** Escalate leads that need investigation without declaring an incident the evidence cannot yet support.
- **Write clean hand-offs.** Separate observation from conclusion, state the asset, the observation and the next action.

## 🧠 Lessons learned

- A **SIEM** collects logs, normalises them, and applies **detection rules** to raise alerts.
- **Event → log → alert → incident**: an alert is a **question**, and only investigation can confirm an incident.
- **Host** logs show what happened on a machine, **network** logs show what travelled between machines. Use both.
- Weigh every alert against its **context** before acting. The answer is often in the schedule, not the title.
- An **unapproved destination** followed by a lost heartbeat is the pattern worth escalating.
- Never name an attacker you cannot prove. **Observation first, conclusion only when the evidence supports it.**

⬅️ [Day 12 · Last Cookie Standing](https://github.com/muhammadzaid2009-sudo/Write-Ups/blob/main/TryHackMe/Advent-Of-Cyber-2026/Day-12-Last-Cookie-Standing.md)

Educational write-up based on an authorized TryHackMe room. Only test systems you own or have explicit permission to assess.
