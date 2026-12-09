# 🏘️ Next Door Neighbour

**Advent of Cyber 2026 · Day 9 · TryHackMe**

![Next Door Neighbour room banner](https://github.com/user-attachments/assets/e321bd3b-d0f1-4b06-8c5b-e7495a26df7e)

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 9) |
| **Room** | https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v |
| **Category** | Broken access control · IDOR · Enumeration |
| **Tools** | Web browser |
| **Tasks covered** | Task 1 (Introduction), Task 2 (One Number Away), Task 3 (Hiding the Number Is Not a Fix) |

## 📖 Overview

![McSkidy and the GET Bandits](https://github.com/user-attachments/assets/7a45c34b-8f6b-405b-88c7-3be56578dac8)

McSkidy knows who she is dealing with now: the web focus, the way they work through a site endpoint by endpoint, the sheer cheek of it. **The GET Bandits.**

The next question is how much damage they have already done. The Gazette's **subscriber portal** worries her most. Thousands of Wareville residents have accounts on it, with their names, addresses and payment details sitting inside. She still has her own subscriber login, so rather than wait to find out what the bandits managed, she will log in as herself and try the first thing they would have tried.

### 🎯 Learning objectives

- Understand what an **IDOR** is and why it happens.
- Spot a number in a web address that you are allowed to change.
- Read another user's private data by changing it.
- Understand why hiding the number does not fix anything.

### 🔌 Connecting to the machine

Review the questions on the connection card, then start the target machine and open `http://MACHINE_IP/` in the browser.

![Connection card](https://github.com/user-attachments/assets/163812ed-ceed-4c0a-8c89-48894ca270c0)

## 🗄️ Task 2 · One Number Away

### The coat check

Picture the coat check at a hotel. You hand over your coat, the attendant gives you **ticket number 42**, and your coat goes on **hook 42**. When you come back, you hand over the ticket and the attendant fetches whatever is on hook 42.

Now picture an attendant who never actually looks at your face. You walk up, say "forty-three please", and they hand you somebody else's coat without a second thought. You did not pick a lock or sneak past anyone. You asked politely for a thing that was not yours, and nobody checked.

Websites do this constantly.

> [!NOTE]
> **IDOR** stands for **Insecure Direct Object Reference**, which is a mouthful for a very simple idea. Websites keep your data in numbered slots, and they often put that number straight into the web address so the site knows which one to fetch. That number is the coat check ticket.
>
> It becomes an IDOR when the site fetches whatever number you ask for **without ever checking whether it is yours**. The number is sitting in the address bar, and you are allowed to type anything you like in there.

### Attack path

```mermaid
flowchart LR
    A["🔑 Log in as McSkidy<br/>mcskidy · user_id=54"] --> B["🔎 Read the address bar<br/>account.php?user_id=54"]
    B --> C["✏️ Change the number<br/>user_id=55, 56, ..."]
    C --> D["👀 Other users' private data"]
    D --> E["📉 Enumerate down to user_id=1"]
    E --> F["🚩 Head of security's notes<br/>Flag"]
```

### Step 1 · Sign in to your own account first

Sign in to the portal with McSkidy's subscriber details:

| Field | Value |
|---|---|
| Username | `mcskidy` |
| Password | `h0meAl0ne2026` |

You land on her account page. It shows her name, her subscription, her address, and the notes the Gazette keeps on her account. All perfectly normal, and all information she is entitled to see.

### Step 2 · Look at the address bar

Now look at the web address at the top of the browser. Not the page, the address bar itself.

![Account page and address bar](https://github.com/user-attachments/assets/12bf8a5c-269c-4e67-904d-d94b8521b6ee)

It ends with something like this:

```http
http://10.112.181.118/account.php?user_id=54
```

| Part | Meaning |
|---|---|
| `account.php` | Which page you want (everything **before** the `?`) |
| `?` | Separates the page from its instructions |
| `user_id` | The parameter **name** |
| `54` | The parameter **value**, McSkidy's slot number |

> [!NOTE]
> A web address carries instructions as well as a location. Everything after the `?` tells the page what to show. Each instruction is a name and a value joined by `=`, and that pairing is called a **parameter**.
>
> The page is not showing her account because she signed in as herself. It is showing her account because **the address says 54**.

### Step 3 · Change one number

Click into the address bar, change `54` to a different number, and press Enter.

Somebody else's account page loads. Their name, their address, their private account notes, all of it, sitting there for you to read.

That is the break-in. No tools, no clever payload, nothing that would look unusual in a log. You asked for a different number and the site gave it to you.

### Step 4 · See how far it goes

Try a few more numbers and the accounts change with them. Every subscriber the Gazette has is sitting behind one of these numbers, and nothing stops you working through them one at a time.

Accounts get created in order, so the smallest numbers are the oldest accounts, which usually means the people who set the whole thing up in the first place. Work your way down to `user_id=1`. That account belongs to the Gazette's **head of security**, and their account notes contain the flag.

> [!NOTE]
> Trying every number in turn is called **enumeration**. A person can do it by hand for a few accounts, but an attacker would write a short script to request every number from 1 upwards and save whatever comes back. A site with fifty thousand subscribers can be emptied in a couple of minutes this way, which is exactly how real-world breaches of millions of customer records have happened.

### Step 5 · Why did that work?

McSkidy logged in properly, with her own real password. So why did the site let her read someone else's account?

![Authentication vs authorisation diagram](https://github.com/user-attachments/assets/d8548e06-f5cd-42b2-bd96-a2814ce318cd)

The missing check is there in **both** requests, not just the second one. When you asked for account 54, the site handed it over without confirming it was yours. It just happened to be yours. The flaw was there the whole time and nothing gave it away until you asked for something you should not have.

| Check | Question it asks | Who answers it |
|---|---|---|
| **Authentication** | "Who are you?" | You, by logging in |
| **Authorisation** | "Are you allowed to have this specific thing?" | The site, **every single time** |

The Gazette portal does the first check and skips the second. It confirms you are logged in as *somebody*, then trusts the number in the address bar to decide what to show you. Being logged in as a user gets treated as permission to see **any** user.

> They checked my ticket. They never checked my face.

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | What is the name of the parameter in the address bar that decides which account is displayed? | `user_id` |
| 2 | What flag is stored in the head of security's account notes? | `THM{n3v3r_ch3ck3d_th3_t1ck3t}` |

![Flag in the head of security's account notes](https://github.com/user-attachments/assets/fa4f19bb-15b5-400c-8974-3ba109da4b31)

## 🕵️ Task 3 · Hiding the Number Is Not a Fix

When a developer finds out their site has an IDOR, the tempting fix is to make the number harder to read. It does not work, and it is worth knowing why.

### Attempt 1 · Disguise the number

Instead of `user_id=54`, the site sends `user_id=NTQ=`, which certainly looks like it means something.

`NTQ=` is just `54` written in **Base64**, a way of rewriting data using a limited set of characters. It is a disguise, **not a lock**. Anything in Base64 can be turned straight back with no password, using the `base64 -d` command or the free web tool **CyberChef**.

```bash
echo "NTQ=" | base64 -d     # 54
echo -n "55" | base64       # NTU=
```

The attacker decodes it, gets 54, adds one, encodes 55, and carries on exactly as before. All the disguise bought was about ten seconds.

### Attempt 2 · Long random identifiers

Instead of counting 1, 2, 3, the site gives every account a long random identifier, so there is no next number to guess. This genuinely helps and is worth doing, but it is **still not a fix**. If an attacker gets hold of a valid identifier some other way, such as a shared link or a forwarded email, the site hands over that account just as happily as before.

**Guessing got harder. Asking did not.**

### The real fix

The only thing that actually closes an IDOR is the site checking, **every single time**, that the account you are asking for is yours before it sends anything back.

> [!IMPORTANT]
> The check has to happen **on the server**, where you cannot touch it. Anything the browser is trusted to enforce can simply be ignored.

McSkidy writes the whole thing up, fires it over to the Gazette, and sits back to look at the flag she pulled out of the head of security's notes. One site, one hole, and she found it before the bandits finished with it.

## 🔑 Key findings

| Finding | Detail |
|---|---|
| IDOR on the subscriber portal | `account.php?user_id=` returns any user's account for any number |
| Missing authorisation check | The site checks you are logged in, but not that the account is yours |
| Sequential IDs | Easy to enumerate from `1` upwards |
| Impact | Names, addresses and private notes of every subscriber exposed, including the head of security's flag |



## 🧠 Lessons learned

- **IDOR** means the site fetches whatever ID you ask for without checking it is yours.
- **Authentication** ("who are you?") is not **authorisation** ("are you allowed this?").
- A single exposed number can become a full data breach through **enumeration**.
- **Obscurity is not security**: encoding or hiding an ID changes nothing.
- Access control must be enforced **server-side, on every request**.

⬅️ [Day 08 · Behind Every Door](https://github.com/muhammadzaid2009-sudo/Write-Ups/blob/main/TryHackMe/Advent-Of-Cyber-2026/Day-08-Behind-Every-Door.md)

Educational write-up based on an authorized TryHackMe room. Only test systems you own or have explicit permission to assess.
