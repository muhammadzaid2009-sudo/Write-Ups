<div align="center">

# 🚪 Behind Every Door

**Advent of Cyber 2026 · Day 8 · TryHackMe**

<img width="960" height="150" alt="Behind Every Door room banner" src="https://github.com/user-attachments/assets/61f1cc77-97ba-424f-b88f-e02d279744bc" />

</div>

<br>

| | |
| :-- | :-- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 8) |
| **Category** | Web enumeration · Directory brute-forcing · Information disclosure |
| **Tools** | Gobuster, web browser |
| **Tasks covered** | Task 1 (Introduction), Task 2 (What is a Hidden Folder Really?), Task 3 (Brute-Forcing the Wareville Gazette) |

<br>

## 📖 Overview

McSkidy has been watching the GET Bandits' pattern for a few days. Every target so far has had a website in common: Echo and Techno don't kick down doors, they click around until they find the one nobody remembered to lock.

Their next target looks like **The Wareville Gazette**, the town's local newspaper site. Before the bandits get there first, McSkidy wants to check the site herself and see what is hiding behind the homepage. Today's trick is how the bandits find pages that were never meant to be found.

### 🎯 Learning objectives

- Explain what a "hidden" web page or folder actually is.
- Understand what **directory brute-forcing** means.
- Use a real tool (**Gobuster**) to discover hidden pages on a website.
- Find an exposed configuration file and use it to log into an admin panel.

### 🔌 Connecting to the machine

Review the questions on the connection card, then start the target VM with **Start Lab Machine** (it takes about 2 minutes to boot) and start the **AttackBox**. The AttackBox opens in split view; if you can't see it, use **Show Split View** at the top of the page. Once the machine is running, open `http://MACHINE_IP/` in the AttackBox browser.

<img width="600" height="400" alt="Connection card" src="https://github.com/user-attachments/assets/e9016874-ec28-4bf7-8561-833469a49393" />

<br>

## 🗄️ Task 2 · What is a Hidden Folder Really?

### How a website is organised

A website is organised like a filing cabinet. The homepage is just one file, and clicking "About Us" or "Contact" opens a different folder on the same web server, just like opening a different folder on your own computer.

<img width="600" height="509" alt="Website folder structure" src="https://github.com/user-attachments/assets/aebbc869-51dd-46bb-a0a1-a5ac265ccd1f" />

### Not every folder has a sign on the door

Think of a school with hundreds of rooms. Most doors have a sign, but somewhere there is a staff-only supply closet with no sign at all. It still opens if you turn the handle; nobody just labelled it for visitors.

Websites have supply closets too: an admin login page, a folder of backup files, or a settings file a developer forgot to delete. None of them are linked from the homepage, but the address still works if you type it in directly.

### How do you find a door with no sign?

Guessing addresses one by one (`/admin`, `/staff`, `/backup`) works, but it takes forever for thousands of guesses. The GET Bandits use **directory brute-forcing**: a tool automatically tries thousands of common names in seconds and reports which ones exist.

### Not all guessing is the same

| Method | How it works | Trade-off |
| :-- | :-- | :-- |
| **Dictionary attack** | Tries the most likely names first, from a wordlist | Fast, and works often enough. This is what Gobuster does by default and what we use today |
| **Pure brute-force** | Tries every possible combination in order (like a 4-digit lock: `0000` to `9999`) | Much slower, but guaranteed to work eventually |

<img width="600" height="593" alt="Dictionary attack versus pure brute-force" src="https://github.com/user-attachments/assets/29e2341d-765e-48ad-b64e-aa6de85948e5" />

Save pure brute-force for when a dictionary attack comes up empty.

### ✅ Questions and answers

**Q1. What do we call it when a tool automatically tries thousands of possible folder or file names on a website to find ones the developer didn't link publicly?**

**Answer:** `directory brute-forcing`

<br>

## 🕵️ Task 3 · Brute-Forcing the Wareville Gazette

### Attack path

```mermaid
flowchart LR
    A["🌐 Gazette homepage<br/>No visible admin link"] --> B["🔎 Gobuster<br/>Find hidden folders"]
    B --> C["📁 /admin<br/>Login page"]
    B --> D["📄 Gobuster -x env<br/>Find config.env"]
    D --> E["🔑 Leaked credentials"]
    C --> F["🚪 Admin dashboard"]
    E --> F
    F --> G["🚩 Flag"]
```

### Step 1 · Look at the target

Open `http://MACHINE_IP` in the browser. The Gazette's homepage shows news articles and a search bar, with no link to any login or admin page. But every publishing site needs some way for staff to post articles, so a hidden door must exist.

<img width="948" height="469" alt="Wareville Gazette homepage" src="https://github.com/user-attachments/assets/36a15080-a79d-40b9-bf4f-235acda94a17" />

### Step 2 · Meet the tool: Gobuster

Gobuster checks hundreds of "doors" per second. It needs two things:

| What Gobuster needs | What it does |
| :-- | :-- |
| A target website | "Which building are we checking?" |
| A wordlist | "Here's the list of door names to try" |

A wordlist is a text file with one guess per line, like `admin`, `login`, `backup`, or `config`. Security professionals maintain large ready-made lists of the most common names, so nobody has to write one from scratch.

### Step 3 · Open a terminal

In the AttackBox, open the terminal icon if no terminal is already running. A dark window with a blinking cursor is normal; nothing happens until you type a command and press Enter.

<img width="1014" height="595" alt="Terminal on the AttackBox" src="https://github.com/user-attachments/assets/8ba2a956-202f-4d3f-8b97-70d7362b9d94" />

### Step 4 · Run the directory scan

```bash
gobuster dir -u http://10.113.181.167 -w /usr/share/wordlists/dirb/common.txt
```

| Part | Meaning |
| :-- | :-- |
| `gobuster dir` | Search for hidden folders and files |
| `-u http://10.113.181.167` | The website to check |
| `-w /usr/share/wordlists/dirb/common.txt` | The list of names to try |

Gobuster tries each name in turn and prints a result whenever it gets a real answer instead of "page not found".

<img width="1909" height="693" alt="Gobuster directory scan output" src="https://github.com/user-attachments/assets/8afae0f2-72fd-4bf8-8fdf-3cba74a55d01" />

> [!TIP]
> If nothing happens or you get an error, double-check that the command is typed exactly as shown. Even one missing space stops it from working.

### Step 5 · Read the results

Each result comes with a status code. These are the ones that matter today:

| Status code | Meaning |
| :-: | :-- |
| `200` | Found and open: a real page you can visit |
| `301` | Found, but it redirects somewhere else; still worth a look |
| `403` | Found, but locked; interesting, but not accessible today |

The result that stands out is `/admin` with status `301`. Visiting it lands on the **Gazette's admin login page**, the one the GET Bandits hope nobody else finds first.

<img width="431" height="418" alt="Admin login page" src="https://github.com/user-attachments/assets/ae63770d-37c6-4b43-ae81-718f8e33dee1" />

### Step 6 · Hunt for exposed files

Finding the door is only half the job; we still need the key. Developers sometimes leave configuration files in the open by mistake, so run Gobuster again, this time looking for files with the `-x` flag:

```bash
gobuster dir -u http://10.113.181.167 -w /usr/share/wordlists/dirb/common.txt -x env
```

The `-x env` flag makes Gobuster try every name on the list with `.env` added to the end (for example `config.env`). Files like these store settings such as database logins and admin passwords so the site's code can read them. They are never meant to be opened by a visitor, but if one sits in a public folder, nothing stops anyone from opening it.

This time a new line appears: `config.env`. It is a **file**, not a folder, so the first scan could never have found it.

<img width="1673" height="730" alt="Gobuster scan with the env extension" src="https://github.com/user-attachments/assets/515ffec6-93c9-4828-903c-8f4a2c81de83" />

### Step 7 · Read the leaked file

Visit `http://10.113.181.167/config.env` directly. The raw contents show in plain text, with no login required.

<img width="1826" height="551" alt="Contents of config.env" src="https://github.com/user-attachments/assets/08c379f5-411d-4bae-8b81-44898d78b776" />

| Field | Value |
| :-- | :-- |
| Username | `admin` |
| Password | `Gazette2026!` |

### Step 8 · Log in

Return to the `/admin` panel and sign in with the credentials from `config.env`.

<img width="1920" height="815" alt="Admin dashboard after login" src="https://github.com/user-attachments/assets/dac0c379-7f17-4037-af98-2be89be446c8" />

The admin panel the GET Bandits were counting on nobody finding now belongs to McSkidy instead.

<img width="600" height="602" alt="McSkidy in the admin panel" src="https://github.com/user-attachments/assets/9c5ce1f4-bb1d-4d1b-b9d4-7fb9ed9965b7" />

### ✅ Questions and answers

| # | Question | Answer |
| :-: | :-- | :-- |
| 1 | What is the path of the hidden admin panel that Gobuster discovered? | `/admin` |
| 2 | What is the admin password disclosed in the `config.env` file? | `Gazette2026!` |
| 3 | What is the flag value after logging in to the admin panel's dashboard? | `THM{WEBSITE_HACKED001}` |

<br>

## 🔑 Key findings

| Finding | Detail |
| :-- | :-- |
| Hidden admin panel | `/admin` (status `301`), not linked anywhere on the homepage |
| Exposed configuration file | `config.env`, readable by anyone without authentication |
| Leaked credentials | Admin username and password stored in plain text in the file |
| Impact | Full access to the Gazette's admin dashboard |

<br>

## 🛡️ How real companies protect against this

The GET Bandits only got this far because a hidden page existed and nobody protected it. Defenders can prevent this by:

- **Never relying on "hidden" as protection.** If a page exists, assume someone will eventually find it.
- **Putting a proper login in front of anything sensitive**, like an admin panel, so finding the page isn't the same as getting in.
- **Removing leftover config and backup files** once they're no longer needed, instead of leaving them in a public folder.
- **Watching for scanning activity.** A directory brute-force creates a recognisable pattern of rapid requests that a defender like McSkidy can spot.

<br>

## 🧠 Lessons learned

- Run **more than one scan**: the first one found the folder, but only the `-x env` scan found the file.
- A page being unlinked does not make it secure; **obscurity is not security**.
- Exposed config files (`.env`) are a classic **information disclosure** mistake and often lead straight to credentials.
- Status codes (`200`, `301`, `403`) tell you quickly which results are worth investigating.

<br>



<br>

<div align="center">

⬅️ [Day 07 · Home (Page) Alone](./Day-07-Home-Page-Alone.md)

<sub>Educational write-up based on an authorized TryHackMe room. Only test systems you own or have explicit permission to assess.</sub>

</div>
