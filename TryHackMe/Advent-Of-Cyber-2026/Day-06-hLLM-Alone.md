<div align="center">

# 🤖 hLLM Alone | AoC 2026 | Day 06 | TryHackMe

**Understanding the Machine Behind the Phishing Campaign**

![Platform](https://img.shields.io/badge/Platform-TryHackMe-212C42?style=for-the-badge&logo=tryhackme&logoColor=white)
![Event](https://img.shields.io/badge/Event-Advent%20of%20Cyber%202026-C11111?style=for-the-badge)
![Category](https://img.shields.io/badge/Category-LLM%20Fundamentals-8957E5?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-2EA043?style=for-the-badge)

<img width="1919" height="723" alt="hLLM Alone room banner" src="https://github.com/user-attachments/assets/23d59aff-3074-4b65-bc58-6c371410df46" />

🔗 **Room:** [tryhackme.com/room/llmfundamentals-aoc2026-2plxn2049t](https://tryhackme.com/room/llmfundamentals-aoc2026-2plxn2049t)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Task 1: Introduction](#-task-1--introduction)
- [Task 2: The Machine Behind the Message](#-task-2--the-machine-behind-the-message)
- [Task 3: Helping McSkidy With LLMs](#-task-3--helping-mcskidy-with-llms)
- [Key Takeaways](#-key-takeaways)

---

## 📌 Overview

| | |
|---|---|
| **Room** | hLLM Alone |
| **Event** | Advent of Cyber (AoC) 2026, Day 06 |
| **Platform** | TryHackMe |
| **Topic** | Large Language Models (LLMs) and their use in security |
| **Scenario** | McSkidy believes a machine, not a human, wrote the phishing emails that emptied Wareville. |
| **Agents Used** | **ELF** (Task 2), **AIDE** (Task 3) |

### 🎯 Learning Objectives

- Explain how a large language model generates text
- Define the concept of next-token prediction
- Use an LLM for security research and email analysis

---

## 🎬 Task 1 | Introduction

<div align="center">
<img width="960" height="150" alt="Task 1 banner" src="https://github.com/user-attachments/assets/3b98c67e-1626-439b-b695-66c9ffd3f7f6" />
</div>

### 📖 Scenario

McSkidy is convinced that a human did not write the phishing email that emptied Wareville. The personalisation was too precise and the volume too fast for any person. She wants to understand the machine behind it, and she needs your help to look under the hood.

### 🔌 Connecting to the Machine

Before moving forward, review the questions in the connection card shown below:

<div align="center">
<img width="600" height="400" alt="Connection card" src="https://github.com/user-attachments/assets/6f494681-a42a-46d6-aaad-bab4dd434788" />
</div>

### ⚙️ Set Up Your Environment

To complete this room, launch the AI Agent by pressing the **Open Agent** button near the top of the task. The room uses two agents:

| Agent | Full Name | Used In | Purpose |
|-------|-----------|---------|---------|
| **ELF** | Everyday Language Friend | Task 2 | Runs on the same LLM technology that generated the Wareville phishing campaign. Use it to explore how LLMs work. |
| **AIDE** | AI Investigation and Detection Engine | Task 3 | Configured specifically for phishing email analysis and security research. |

<div align="center">
<img width="1919" height="637" alt="AI agent panel" src="https://github.com/user-attachments/assets/6f28cb92-da31-452c-ac7e-a69f679063eb" />
</div>

---

## 🧠 Task 2 | The Machine Behind the Message

McSkidy has been alone in Wareville since Day 3. The SOC hall is running and the alerts are stacking up. Between monitoring the town's network traffic and keeping the lights on at TBFC headquarters, she keeps returning to one question: **how did that email fool everyone?**

You already know what happened. A single phishing campaign, with every email personalised by name, role, and manager, emptied the whole town in a morning.

<div align="center">
<img width="1800" height="1200" alt="Phishing campaign illustration" src="https://github.com/user-attachments/assets/0e43dcd5-fd79-40ab-bfad-db33ce189b27" />
</div>

Writing one convincing email is hard enough. Writing hundreds, each perfectly personalised, all at once, is not something a person does. **It is something a machine does.** That machine is called a **large language model (LLM)**.

---

### 🔤 How LLMs Generate Text

Think about the autocomplete on your phone. Type "Happy" and it suggests "Christmas". Type "I hope you have a" and it suggests "wonderful" or "great". Your phone is not reading your mind. It makes an educated guess based on which words tend to follow each other.

LLMs work the same way, at a much larger scale. They are trained on billions of sentences covering:

- Which words tend to follow which other words
- What a professional HR email sounds like
- How a person signs off a company-wide announcement

When the attacker fed each employee's name and job title into the model, it did not think or understand. **It predicted.** Each word was chosen because it was the most likely next word given everything before it. The email sounded like it came from a real HR team because real HR emails are exactly what the model learned from.

---

### 🎯 Next-Token Prediction

> [!NOTE]
> **Theory: Tokens**
> A **token** is roughly one word. Short, common words sometimes share a token, and longer words may split into two or three.

The model works in a loop:

1. Read everything in the message so far.
2. Pick the single most probable next token.
3. Add that token to the message.
4. Repeat until the email is complete.

One step at a time, over and over. **That is the whole mechanism.**

<div align="center">
<img width="1800" height="1200" alt="Next-token prediction diagram" src="https://github.com/user-attachments/assets/13e0b3d6-8f2f-4f7b-a945-b2c10e5df085" />
</div>

---

### ⚡ The Transformer

LLMs are built on an architecture called the **transformer**. Unlike older systems that read text word by word from left to right, the transformer **reads the whole input at once**. It considers every word in relation to every other word simultaneously.

That is what kept each phishing email coherent from opening to sign-off, with the employee's name, role, and manager consistent throughout. Every modern AI chatbot you have used is built on a transformer-based LLM.

---

### 💬 Using ELF

Switch to **ELF** in the agent panel. It runs on the same transformer-based technology used to craft the phishing campaign. Millions of people use the same technology every day for ordinary tasks such as writing emails, summarising long documents, and answering questions. ChatGPT, Claude, Microsoft Copilot, and Google Gemini are all built on LLMs.

#### Open ELF and Have a Conversation

Start with something simple:

```text
Write a short out-of-office message for the Christmas period.
```

ELF produces full, naturally structured sentences that sound like something a real person would send. That is next-token prediction: text that matches the pattern of thousands of professional messages in its training data.

> [!WARNING]
> **The catch: hallucination.**
> Because the model predicts *probable* text rather than looking up facts, it can produce something that sounds completely correct but is not: a phone number that does not exist, a company policy that was never written, a statistic from nowhere.
> This is a side effect of how the technology fundamentally works, not a bug that will be fixed. **Fluent and confident does not mean accurate.**

<div align="center">
<img width="1189" height="847" alt="ELF out-of-office response" src="https://github.com/user-attachments/assets/b76ae3e5-a72c-4b41-a88a-7288bdc91a5a" />
</div>

---

### ✅ Questions & Answers (Task 2)

#### Q1 | What does an LLM predict at each step to generate its output?

**Answer:** `next token`

#### Q2 | What do we call it when an LLM produces something that sounds correct but is actually wrong?

**Answer:** `hallucination`

#### Q3 | Ask ELF: "How does next-token prediction work?" ELF ends its explanation with a specific phrase. What is it?

<div align="center">
<img width="1166" height="357" alt="ELF explanation ending phrase" src="https://github.com/user-attachments/assets/29e4091d-840f-4de4-816f-3db7792617c1" />
</div>

**Answer:** `one token at a time`

| # | Question | Answer |
|:-:|----------|--------|
| 1 | What an LLM predicts at each step | `next token` |
| 2 | Correct-sounding but wrong output | `hallucination` |
| 3 | Phrase ELF ends its explanation with | `one token at a time` |

---

## 🛡️ Task 3 | Helping McSkidy With LLMs

### 🧑‍💻 Meet AIDE

Like ELF, **AIDE** (AI Investigation and Detection Engine) is McSkidy's AI assistant, built into her SOC at Wareville. It helps her analyse threats, investigate incidents, and find vulnerabilities. We use it for two common security tasks:

1. Analysing a phishing email
2. Securing Wareville's harbour, the likely next target of attackers

---

### 📧 LLM for Email Analysis

Mature security teams use LLMs to support research and automate routine tasks. Email analysis is one of the simplest. Here is the phishing email that tricked Wareville into taking a holiday and leaving town:

```text
From: townhall@warevile.thm
To: sarah@wareville.thm
Subject: 🎄 You've Earned It: A Fully Paid December Off!

Dear Sarah,
We are thrilled to share some wonderful news with you.
In recognition of everything the team has achieved this year,
Wareville is giving you the entire December off, fully paid!

To confirm your holiday and collect your end-of-year gift,
please click the link below before this Friday:
  [*] https://tbfc-holiday-2026.thm/confirm

Warmest wishes and a wonderful December,
Wareville Townhall, Human Resources Team
```

#### 🪜 Practice Steps

1. Enter this prompt so AIDE knows what you want and how to respond:
   ```text
   I will send you an email. Analyse whether it is phishing and explain why.
   ```
2. AIDE confirms it is ready to receive the email.
3. Copy the **whole email** and paste it into the chat as text.

<div align="center">
<img width="1713" height="570" alt="AIDE phishing email analysis" src="https://github.com/user-attachments/assets/ed95d3be-5e59-4333-96cc-bc4d3599613d" />
</div>

You should receive a similar response, which answers questions 1 and 2 below. This email is trivial to analyse, but well-trained LLMs are exceptional at detecting far more sophisticated phishing emails, and they do it much faster than humans. Security teams use similar techniques to automate the investigation of thousands of malicious events, scripts, and emails every day.

---

### 🔬 LLM for Security Research

LLMs are also great at **research and topic summarisation**, two skills you will need often in a cyber career. Suppose McSkidy must secure Wareville Harbour against an inevitable intrusion, with limited time and no prior harbour-security experience. She can start with a broad question and dig deeper prompt by prompt until the protection steps are clear.

<div align="center">
<img width="1800" height="1200" alt="Wareville Harbour illustration" src="https://github.com/user-attachments/assets/d245b471-03e5-4521-ae84-788df798f316" />
</div>

#### 🪜 Practice Steps

| Step | Prompt | Purpose |
|:----:|--------|---------|
| 1 | `What is Wareville Harbour?` | Gives a rough idea of how the harbour operates |
| 2 | `What services are most critical to protect there?` | Summarises what to secure first |
| 3 | `How can attackers exploit each of these services?` | Gives actionable guidance on what to prepare for |

> [!TIP]
> **Why multi-stage prompting works.**
> Following these steps teaches you how the harbour operates, what exists there, what to protect first, and how. This beats jumping straight to step 3, because understanding the problem first helps you guide AIDE and **spot its hallucinations**. Overtrusting AI without knowing the topic is very risky.

Try the steps yourself, and dig even deeper to answer question 3.

---

### 🔗 How Does AIDE Work?

Where did AIDE learn about phishing analysis or the Wareville Harbour?

- **Training data:** modern LLMs are trained on millions of documents across many topics, including malicious emails.
- **External search:** LLMs can search the web to get up-to-date information.
- **Internal knowledge:** LLMs can integrate with Google Drive, Gmail, Teams, and many other apps to find answers in an organisation's own documentation.

The screenshot below shows how this looks in ChatGPT (Apps/Plugins) and Claude (Connectors):

<div align="center">
<img width="2547" height="751" alt="ChatGPT Apps and Claude Connectors" src="https://github.com/user-attachments/assets/9fe6f88b-d119-47c4-843b-40159ee8506b" />
</div>

---

### 🏁 Wrapping Up

With AIDE at her side, McSkidy analysed a phishing email that lured all of Wareville into a "fully paid December". She then secured a harbour she had never defended before. LLMs can help with many security tasks, so you are encouraged to use them in your future work.

---

### ✅ Questions & Answers (Task 3)

#### Q1 | Follow the steps in the LLM for Email Analysis section. What suspicious URL did AIDE highlight in the email?

**Answer:** `https://tbfc-holiday-2026.thm/confirm`

#### Q2 | AIDE confirmed the sender email is suspicious. What attack has been used to make the sender look trusted?

**Answer:** `Typosquatting`

> The sender domain `warevile.thm` is a near-miss of the legitimate `wareville.thm`.

#### Q3 | Follow the steps in the LLM for Security Research section and dig deeper. What flag did you get after learning how to secure the lighthouse sensor?

<div align="center">
<img width="1920" height="986" alt="Lighthouse sensor flag" src="https://github.com/user-attachments/assets/ec1c64e9-98f0-490c-a499-ccd292094129" />
</div>

**Answer:** `THM{lighthouse_secured!}`

| # | Question | Answer |
|:-:|----------|--------|
| 1 | Suspicious URL highlighted by AIDE | `https://tbfc-holiday-2026.thm/confirm` |
| 2 | Attack used to make the sender look trusted | `Typosquatting` |
| 3 | Flag for securing the lighthouse sensor | `THM{lighthouse_secured!}` |

---

## 💡 Key Takeaways

- **LLMs predict, they do not understand.** Each token is chosen as the most probable continuation of the text so far.
- **Scale is the attacker's advantage.** One model can generate hundreds of personalised phishing emails in minutes.
- **Hallucination is built in.** Fluent, confident output can still be wrong, so always verify.
- **Transformers read everything at once**, which keeps long text coherent and consistent.
- **LLMs are strong defensive tools.** They speed up phishing analysis, research, and summarisation.
- **Prompt in stages.** Build understanding first, then go deeper, so you can catch AI mistakes.
- **Spot the typosquat.** Always check sender domains character by character (`warevile` vs `wareville`).

---

<div align="center">

*Written as part of TryHackMe's Advent of Cyber 2026.*
*Happy hunting! 🎄*

</div>
