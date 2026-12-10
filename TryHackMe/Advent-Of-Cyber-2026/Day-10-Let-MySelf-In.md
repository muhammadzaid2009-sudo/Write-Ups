# 🔓 Let Myself In

**Advent of Cyber 2026 · Day 10 · TryHackMe**

![Let Myself In room banner](https://github.com/user-attachments/assets/c6a9e6d8-ddb1-4be8-b329-befc2ab499f2)

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 10) |
| **Room** | https://tryhackme.com/room/sqli-aoc2026-doaxahxvpp |
| **Category** | Authentication bypass · SQL injection |
| **Tools** | Web browser (no AttackBox or VM needed) |
| **Tasks covered** | Task 1 (Introduction), Task 2 (Breaking In) |

## 📖 Overview

![McSkidy alone in the SOC hall](https://github.com/user-attachments/assets/b7440676-cba2-4149-9664-c09a35f7d398)

It started with an email. A too-good-to-be-true holiday giveaway (a fully paid December off, courtesy of the boss) landed in every inbox in Wareville at once. The whole town packed their bags and left. Every last resident, except McSkidy.

Now she is holding the fort alone from her SOC hall, the nerve centre where every one of the town's systems reports in. She has spent weeks tracking the crew behind the breaches and alerts across Wareville, and by now she knows them by name: **the GET Bandits**, the web application hackers.

The alert flashing on her board shows the Bandits' signature again, this time against the **Bank of Wareville Admin Portal**: an **authentication bypass** that passes straight through the login page without a valid password. They got in, and they left a stash of their own files on the dashboard behind that login. McSkidy is going in after them the exact same way. No key. No password.

### 🎯 Learning objectives

- Understand what an **authentication bypass** is and why login pages are prime targets.
- Understand what **SQL injection** is and why it is dangerous.
- Bypass a login using a basic SQL injection payload.
- Understand how **parameterised queries** prevent SQL injection.

### 🔌 Deploying the site

Click the green **View Site** button at the top of Task 2. The Bank of Wareville portal loads in the split-screen view on the right.

![View Site card](https://github.com/user-attachments/assets/10eabac1-8e45-44ba-96cf-62c1680ed80d)

> [!NOTE]
> There is no AttackBox or VM to configure here. Everything happens in your browser, so once the site loads, you are ready to go.

## 🗄️ Task 2 · Breaking In

### What is an authentication bypass?

Almost every serious application puts a login in front of the good stuff: admin panels, customer records, payment systems. That login is the front door, and an **authentication bypass** is any trick that gets an attacker through it without valid credentials. No stolen password, no leaked key, just a flaw that convinces the application you are already allowed in.

It is one of the first things attackers reach for, because slipping past a single login often lands you straight in an admin account. That is why broken authentication has its own place in the [OWASP Top 10](https://top10.owasp.org/2021/A07_2021-Identification_and_Authentication_Failures/index.html).

| Technique | Example |
|---|---|
| **Default or weak credentials** | Leftover accounts like `admin` / `admin` that nobody changed |
| **Logic flaws** | Browsing straight to a page that never checks you logged in, or tampering with a value like `isAdmin=false` |
| **Session and token tricks** | Guessing, replaying, or forging the cookie or token the app uses to remember who you are |
| **SQL injection** | Feeding the login form input that rewrites the database query so it approves you anyway (**today's focus**) |

These are not just classroom exercises. In 2022, a flaw in F5's BIG-IP gear (`CVE-2022-1388`) let unauthenticated attackers skip the login on its management interface entirely, and the humble `' OR 1=1 --` login bypass has been turning up in real breaches for over two decades.

### What is SQL injection?

Most web apps store their data (usernames, passwords, account balances) inside a database. To talk to it, they use a language called **SQL** (Structured Query Language). When you log in, the application usually drops what you typed straight into a SQL query:

```sql
SELECT * FROM users WHERE username = 'mcskidy' AND password = 'letmein';
```

If the database finds a matching row, you are in. The trouble starts when the app trusts your input too much. If it does not **sanitise** it (clean and check it so it cannot be treated as code), you can smuggle your own SQL into those fields and rewrite what the query does. That is **SQL injection**, consistently one of the most common and most damaging web vulnerabilities, capable of leaking whole databases or handing over accounts that were never yours.

### How `' OR 1=1 --` works

Typing `' OR 1=1 --` into the username box rewrites the query above into this:

```sql
SELECT * FROM users WHERE username = '' OR 1=1 -- ' AND password = '';
```

| Part | What it does |
|---|---|
| `username = ''` | The opening `'` we typed closes the username early, leaving it empty |
| `OR 1=1` | `1=1` is always true (a **tautology**), and joining it with `OR` makes the whole condition true regardless of username or password |
| `-- ' AND password = ''` | `--` starts a **SQL comment**, so the database throws away everything after it, the password check included |

![SQL injection query breakdown](https://github.com/user-attachments/assets/57090b20-f48a-4667-a8c8-aeb4c559d569)

Instead of "find the user whose username and password both match", the query now means "find any user where the username is empty or where 1=1". Since 1=1 is always true, that matches **every row** in the table. The app sees rows come back, assumes the login succeeded, and waves you through. No password needed, just a quote dropped in the right place.

### Attack path

```mermaid
flowchart LR
    A["🌐 Bank of Wareville<br/>Admin login"] --> B["👀 Query Preview panel<br/>Input sits inside quotes"]
    B --> C["💉 Inject payload<br/>' or 1=1--"]
    C --> D["🔓 Query always true,<br/>password check commented out"]
    D --> E["🚪 Admin dashboard"]
    E --> F["🚩 Flag + Bandits' Operation Files"]
```

### Step 1 · Look at the login portal

Open the portal in the split-screen view. It is a tidy admin login with a username field, a password field, and one detail the developers should never have shipped to production: a **Query Preview** panel that shows the exact SQL query being built in real time as you type.

Type something ordinary into both fields first and watch where your input lands inside the query.

> [!TIP]
> The preview panel is your best clue. Every time you change your input, watch how the query changes, and pay special attention to the quotes wrapped around your text.

### Step 2 · Pick the lock

Three ideas to combine:

- Look at where your input sits inside the query. The quotes around it are what you need to **break out of**.
- Use a **tautology**, a condition that is always true.
- Use a **comment** (`--`) to make the database ignore the rest of the query, such as the password check.

### Step 3 · Inject the payload

Enter this in the username field:

```text
' or 1=1--
```

The live preview shows the query logic break the moment the payload lands.

### Step 4 · You are in

The portal opens onto the **admin dashboard**, with the flag front and centre. The real prize is the intel inside: the GET Bandits' **Operation Files**, a log of the endpoints the crew has been hitting across Wareville, from the Town Hall records to the TBFC portals.

### Step 5 · How the bank should have built it

Once you are in, the dashboard also shows a side-by-side comparison of the vulnerable query and a safer one built with **parameterised queries** (also called **prepared statements**). With these, user input is always treated as **data**, never as executable SQL. McSkidy's `' OR 1=1 --` would just be stored as a very odd username instead of being run as a command. More in the [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

### ✅ Questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | What type of vulnerability allows an attacker to manipulate SQL queries through user input? | `SQL Injection` |
| 2 | What is the flag displayed on the admin dashboard after successfully bypassing the login? | `THM{SN34K3D_P45T_TH3_FR0NT_D00R}` |
| 3 | What type of SQL query defence treats user input as data rather than executable code? | `Parameterised Queries` |
| 4 | In SQL, what is the name for the `--` sequence that tells the database to ignore the rest of a line? | `comment` |

**Q2 payload used:** `' or 1=1--`

![Admin dashboard with the flag](https://github.com/user-attachments/assets/e5631a50-90c7-4fed-b866-6a5087e04e3f)

## 🔑 Key findings

| Finding | Detail |
|---|---|
| SQL injection in the login form | Username input is placed directly into the SQL query without sanitising |
| Authentication bypass | `' or 1=1--` makes the condition always true and comments out the password check |
| Query Preview left in production | Exposes the exact query being built, handing attackers a map |
| Impact | Full access to the admin dashboard and the Bandits' Operation Files |

## 🛡️How to Protect Against this

The GET Bandits only got in because the app trusted what was typed into a form. Defenders can prevent this by:

- **Using parameterised queries (prepared statements)** so input is always data, never code.
- **Validating and sanitising input** as an extra layer, not as the only defence.
- **Never exposing debug features in production**, like a live query preview.
- **Giving the database account least privilege**, so a successful injection can do less damage.
- **Monitoring login attempts** for injection patterns like quotes, `OR 1=1` and `--`.

## 🧠 Lessons learned

- An **authentication bypass** gets you past a login without valid credentials, and SQL injection is one of the classic ways to do it.
- Always look at **where your input lands** in the query and break out of the quotes around it.
- A **tautology** (`1=1`) plus a **comment** (`--`) turns a strict login check into one that always passes.
- The fix is **parameterised queries**: treat user input as data, never as code.
- Debug and preview panels left in production hand attackers the blueprint.

⬅️ [Day 09 · Next Door Neighbour](https://github.com/muhammadzaid2009-sudo/Write-Ups/blob/main/TryHackMe/Advent-Of-Cyber-2026/Day-09-Next-Door-Neighbour.md)

Educational write-up based on an authorized TryHackMe room. Only test systems you own or have explicit permission to assess.
