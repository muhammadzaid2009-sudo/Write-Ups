# 🧤 The Pickpocket

**Advent of Cyber 2026 · Day 14 · TryHackMe**

![The Pickpocket room banner](https://github.com/user-attachments/assets/9810a16f-bd06-41b0-8095-56b26186400f)

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 14) |
| **Room** | https://tryhackme.com/room/malwareawareness-aoc2026-593d0b1e31 |
| **Category** | Malware awareness · Info stealers · Credential security |
| **Tools** | Practice machine terminal, `peek-passwords.sh` (safe stand-in info stealer) |
| **Tasks covered** | Task 1 (Introduction), Task 2 (What is Malware?), Task 3 (There's No Such Thing as Free Software), Task 4 (Catch It in the Act) |

## 📖 Overview

It is "Blackout" week in Wareville. The GET Bandits, **Echo and Techo**, have cut the town's power, and McSkidy is working by the glow of a backup generator, picking through the tools the Bandits left behind.

On one recovered machine she finds something small and unremarkable: a tiny program sitting quietly in the background. But it had been **lifting the saved passwords out of people's web browsers**, one machine at a time, all across town. That is how the Bandits strolled into every computer in Wareville as if they owned it.

That little program is **malware**. This room is about **awareness**, not code: what this kind of malware does, why it works, and the handful of simple habits that stop it cold.

### 🎯 Learning objectives

- Understand what malware is, and the myths that let it succeed.
- Recognise the main **types of malware** and how they differ.
- See how an **info stealer** lifts the passwords saved in your web browser.
- Learn the habits that stop it: a **password manager**, **MFA**, and careful downloads.
- Watch a safe stand-in info stealer at work, and see a password manager shut it down.

### 🔌 Connecting to the machine

Review the questions in the connection card, then press **Start Machine**. Give it a couple of minutes to boot, since you will use it in the hands-on task.

![Connection card](https://github.com/user-attachments/assets/f5d13f2d-31b8-474c-93f9-12e046e34620)

### 🧭 Room at a glance

```mermaid
flowchart LR
    A["🦠 What is malware?<br/>Types and myths"] --> B["🎣 How it gets in<br/>'Free' software, fake downloads"]
    B --> C["🌐 Why browser passwords<br/>are a jackpot"]
    C --> D["🛡️ The habits<br/>Password manager, MFA, safe downloads"]
    D --> E["🧪 Hands-on<br/>Run the safe stealer"]
    E --> F["🚩 Flag + vault stays empty"]
```

## 🦠 Task 2 · What is Malware?

**Malware** is short for **malicious software**: a program written to do something harmful to you, your computer, or your information, usually without you realising it is there.

It is software like any other program. The only difference is that it was built to work **against** you rather than for you. It does not need to be loud or dramatic. The best malware is the kind you never notice, like the little program McSkidy found.

### 🧱 Myths worth clearing up

Believing these is exactly what lets malware do its job.

| Myth | Reality |
|---|---|
| *"I'd know if my computer was infected."* | Usually not. The most successful malware stays hidden and keeps your computer working normally, so you have no reason to suspect anything. |
| *"It only happens if you visit dodgy websites."* | Trustworthy-looking downloads, email attachments, and even ads on normal websites can carry it. |
| *"Antivirus means I'm completely safe."* | Antivirus is helpful, but it is a **safety net, not a force field**. New malware appears faster than any single tool can catch it. Your habits matter just as much. |
| *"It's only a problem for big companies."* | Everyday people are targeted constantly, because their passwords, bank logins and accounts are valuable and often less protected. |

### 🧬 The main types of malware

Malware is a family. Here are the members you are most likely to hear about:

| Type | In plain English | Everyday analogy |
| :--- | :--- | :--- |
| **Virus** | Hides inside a file or program and spreads when you run it | A cold that spreads when people share things |
| **Worm** | Spreads by itself across a network, no clicking needed | A weed that spreads on its own |
| **Trojan** | Pretends to be something safe so you'll open it | A gift box with something nasty inside |
| **Ransomware** | Locks your files and demands payment to unlock them | A burglar who changes your locks and charges you for the key |
| **Spyware / info stealer** | Quietly watches and steals your data | A pickpocket going through your pockets unnoticed |
| **Adware** | Buries you in ads and tracks what you do | Junk mail that never stops |

The program McSkidy found is the fifth one, the **pickpocket**. It is called an **info stealer** (short for information stealer), and it is the one we follow for the rest of this room.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | What two words is "malware" short for? | `Malicious Software` |
| 2 | Which type of malware pretends to be something safe so that you'll open it? | `Trojan` |
| 3 | Which type of malware quietly watches and steals your data? (One word) | `Spyware` |

## 🎣 Task 3 · There's No Such Thing as Free Software

McSkidy knows what she is dealing with. The next question matters most for the rest of Wareville: **how did it get onto everyone's machines, and how do we make sure it can't hurt us again?**

### How a pickpocket gets into your pocket

An info stealer can't do anything until **someone runs it**, so its whole job is to trick you into running it. The common tricks are surprisingly ordinary:

| Trick | What it looks like |
|---|---|
| **"Free" versions of paid software** | A cracked game, a "free" copy of an expensive program, an activation tool that "unlocks" paid features. Among the most common ways info stealers spread. |
| **Fake downloads** | A site that looks like the real thing and offers the installer you searched for, except the installer has a passenger. |
| **Ads and search results that aren't what they claim** | Attackers pay to show fake download links at the top of search results. |
| **Email attachments and links** | The old classic: an attachment that "needs" you to open it. |

![How info stealers spread](https://github.com/user-attachments/assets/1094b3ae-a3ff-4258-90e9-91d935db177d)

> [!IMPORTANT]
> If something valuable is being handed to you for free, **stop and ask why**. Making good software costs real money. When the price tag disappears, the cost usually hasn't. It has just been moved somewhere you can't see, and very often **you and your data are the payment**. There is no such thing as free software, only software where you haven't spotted the price yet.

### Why your browser's saved passwords are a jackpot

When you tell your browser "yes, remember this password," it saves it on your computer so it can fill it in next time. That is convenient. It is also exactly what the info stealer came for.

The saved passwords are kept **encrypted**, so a stranger can't just read the file. But the **key that unscrambles them is on the same computer**, because your browser needs it to fill your passwords in for you.

```mermaid
flowchart LR
    A["👤 You run something<br/>'free' or fake"] --> B["🦠 Info stealer runs<br/>as you, on your PC"]
    B --> C["🔑 Asks for the key<br/>the way your browser does"]
    C --> D["🔓 Unscrambles every<br/>saved password"]
    D --> E["📤 Sends them to<br/>the attacker"]
```

When a program runs **as you, on your computer**, it can ask for that key the same way your browser does and unscramble every saved password in a fraction of a second. No cracking, no guessing. To the computer, the info stealer looks just like you asking to see your own passwords.

![Browser passwords and the key on the same machine](https://github.com/user-attachments/assets/0bb8de47-7184-4b54-8a5c-b145dd3b9e31)

That is why the Bandits walked into every machine in Wareville: everyone had let their browser remember everything.

### 🛡️ The habits that shut it down

| # | Habit | Why it works |
|---|---|---|
| 1 | **Use a password manager instead of your browser** | It is a separate app that stores passwords in a locked vault behind **one strong master password** that you type and that isn't sitting unlocked on the machine. A stealer that grabs the vault file gets a locked box with no key. A good manager also creates long, **unique** passwords so one leak can't unlock everything else. |
| 2 | **Turn on MFA (two-step verification)** | Even someone with your password still needs a second thing: a code from an app, a tap on your phone, or a physical key. A second lock on the door, and it takes minutes to switch on. |
| 3 | **Be careful what you download** | Get software from the maker's own website or an official app store. Skip "free" cracked versions entirely. Treat downloads from ads, random links or unexpected emails as **guilty until proven innocent**. |

Once your passwords are in the manager, **clear the ones already saved in your browser**, so there is nothing left for a stealer to grab.

> [!NOTE]
> **Honest caveats:**
> - A password manager isn't magic. Malware already running as you can sometimes capture the master password as you type it. But it defeats the quick, silent file-grab that emptied every browser in Wareville.
> - Clever stealers sometimes grab your logged-in **session** too, which can occasionally bypass the second step. That is not a reason to skip MFA. It is a reason to **combine all three habits** rather than rely on any one.

Do those three things and the pickpocket comes up almost empty-handed.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | According to this task, what should you use instead of your browser to store your passwords? (Two words) | `Password Managers` |
| 2 | What is the name of the security habit, often called "two-step verification," that requires a second thing besides your password to log in? (Two words, or its three-letter abbreviation) | `Multi-Factor Authentication` |
| 3 | The info stealer can read your scrambled browser passwords because the key that unlocks them is kept on the same [ ? ] as the passwords. (One word) | `Computer` |
| 4 | Is a cracked copy of expensive software a safe way to save money? (Yea/Nay) | `nay` |

## 🧪 Task 4 · Catch It in the Act

Time to watch a pickpocket work. You will run a **safe stand-in** for the Bandits' info stealer inside a locked-down practice machine, to see exactly what it took from Wareville, then see the defence that stopped it.

> [!NOTE]
> Nothing here touches a real browser or a real account. The machine is pre-loaded with **made-up logins for fictional Wareville residents**, and the tool only reads that practice data. It is a museum exhibit behind glass, not a loaded weapon.

### Step 1 · Open the quarantined tool

On the practice machine started in Task 1, open a terminal on the desktop and move into the folder where McSkidy quarantined the recovered tool:

```bash
cd ~/recovered-tool
```

List what is there:

```bash
ls
```

You will see the tool `peek-passwords.sh` alongside its helper `peek-passwords.py`. You only need to run the first one.

### Step 2 · Run the stand-in stealer

This does exactly what the real one did: read the browser's saved passwords.

```bash
./peek-passwords.sh
```

In a couple of seconds, the tool pulls **every login the residents saved in their browsers** and prints the usernames and passwords in **plain text**. No locked vault, no master password, nothing in its way. This is the whole attack, and it really is this quick and this quiet.

One resident's entry contains **this room's flag in place of a password**.

![Stolen logins and the flag](https://github.com/user-attachments/assets/8455a719-71ad-48ec-8ba7-61b007ca38f7)

### Step 3 · See the defence in action

One resident, **Van Freezy**, took McSkidy's advice and kept her bank login in a **password manager** instead of her browser. Try to open her vault the way the stealer would:

```bash
./peek-passwords.sh --target vault
```

![Vault attempt comes up empty](https://github.com/user-attachments/assets/20f9725c-6db4-4d80-8739-a58ac7702e1d)

This time the tool comes up **empty**. The vault is locked behind a master password that lives only in Van Freezy's head, not on the machine. The pickpocket reaches into the pocket and finds nothing worth taking.

| Target | What the stealer got |
|---|---|
| Browser-saved passwords | ❌ **Everything**, in plain text |
| Password manager vault | ✅ **Nothing** |

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | What is the flag hidden among the stolen logins? | `THM{y0ur_br0ws3r_sp1lls_secr3ts}` |
| 2 | When you pointed the tool at the password manager vault, what did it manage to steal? (One word) | `Nothing` |

## 🔑 Key findings

| Finding | Detail |
|---|---|
| Malware type | **Info stealer** (spyware), the "pickpocket" |
| Target | Passwords saved in the web browser |
| Why it works | The decryption key sits on the same machine as the encrypted passwords, so a program running as the user can unscramble them in seconds |
| Typical delivery | "Free" or cracked software, fake downloads, malicious ads, email attachments |
| What stopped it | Using a **password manager** with a master password that is not stored on the machine |
| Impact on Wareville | Every machine that let the browser remember everything was open to the Bandits |

## 🛡️ Protect Yourself 

- **Use a password manager** instead of browser-saved passwords, and clear what is already saved in the browser.
- **Enable MFA everywhere** it is offered, and combine it with the other habits, since session theft can sometimes bypass it.
- **Download only from official sources**: the maker's website or an official app store.
- **Avoid cracked or "free" versions** of paid software completely.
- **Keep antivirus**, but treat it as a safety net rather than a guarantee.
- **Use unique, long passwords** per site so one leak cannot unlock the rest.

## 🧠 Lessons learned

- **Malware** is software built to work against you, and the sneakiest kind is the sort you never notice.
- An **info stealer** lifts your data, especially browser-saved passwords, because the key is on the same machine.
- It usually arrives disguised as something you wanted, often **"free" software**.
- **Password manager + MFA + careful downloads** together are what left the pickpocket empty-handed.
- No single tool is magic: **combine the habits**.

⬅️ [Day 13 · Neighbourhood Watch](https://github.com/muhammadzaid2009-sudo/Write-Ups/blob/main/TryHackMe/Advent-Of-Cyber-2026/Day-13-Neighbourhood-Watch.md)

Educational write-up based on an authorized TryHackMe room. Only test systems you own or have explicit permission to assess.
