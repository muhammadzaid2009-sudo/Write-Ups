# Top of the Stairs | AoC 2026 | Day 21 | TryHackMe

<img width="1915" height="718" alt="image" src="https://github.com/user-attachments/assets/c67554a5-a659-4229-a659-e6605bb00485" />

🔗 **Room:** https://tryhackme.com/room/privilegeescalation-aoc2026-2owxuuuvpt

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 21 |
| **Tools Used** | `ssh`, `id`, `sudo`, `nano`, a custom exploit (`library.c`, `exploit.sh`) |
| **Skills** | [Privilege escalation](https://attack.mitre.org/tactics/TA0004/), [SUID](https://en.wikipedia.org/wiki/Setuid) binaries, enumeration before exploitation, [CVE-2025-32463](https://nvd.nist.gov/vuln/detail/CVE-2025-32463) (sudo `--chroot`) |

---

## 📑 Table of Contents

1. [Task 1 | The Final Stand Begins](#task-1--the-final-stand-begins)
2. [Task 2 | From Foothold to root](#task-2--from-foothold-to-root)
3. [Task 3 | Finding the Weakness](#task-3--finding-the-weakness)
4. [Task 4 | The Climb](#task-4--the-climb)
5. [Quick Reference](#-quick-reference)
6. [References](#-references)

---

## Task 1 | The Final Stand Begins

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/42c3f279-cb8c-42d8-ac44-29644ed96b5b" />

The SOC hall goes quiet for exactly one second. Echo has just dropped the truth McSkidy waited all December to hear: the phishing wave, the break-ins, the GET Bandits picking Wareville apart endpoint by endpoint, all of it was a single **authorized penetration test**, signed off one sleepless night by a TBFC employee who then took the holiday and forgot the whole thing. Every intrusion had been authorized.

Then a monitor behind them flares red. **TECHO: ROGUE.** Echo's own partner, seeing just how wide open Wareville truly was, has swapped the white hat for a black one. This time the attack is real, and it is already underway.

A second name lights up on the same monitor: **techo-relay.** It is the same grid relay box the GET Bandits held during the town-wide blackout weeks ago, the one McSkidy fought so hard to take back. Echo never got around to decommissioning it, and Techo has quietly reclaimed root on it while everyone thought that case was closed. He has not pulled the trigger yet. Wareville survived one blackout already; nobody wants to find out what a second one, aimed on purpose this time, looks like.

<img width="1800" height="1950" alt="image" src="https://github.com/user-attachments/assets/3e2e1e3b-05dc-4897-afbb-307d4e933cbe" />

### 🎯 Where You Come In

This is the final stand, and you are playing McSkidy with Echo at your side. She has fought the GET Bandits for three weeks now, sometimes defending, sometimes striking back. Now the two of you go on the offensive together, because the fastest way to keep Techo from finishing what he is threatening on `techo-relay`, and corner him for good, is to break into the infrastructure he is running from.

Echo has already done the hard part of getting you a way in. On `techo-relay`, we hold a **foothold**: a working login for a low-privilege account, `bandit-hunter`, with the password `CatchMeIfYouCan`. That sounds like a win, and it is a start. But a login to an ordinary account is not the same as control of the machine. The grid override Techo is holding as leverage, and the files that will tell us where he went next, sit behind admin-only permissions we do not have yet.

### 📦 What This Room Delivers

Over the next three tasks we will close that gap. We will connect to `techo-relay`, hunt for the weakness on the box that Techo is exploiting, and climb from that low-privilege foothold all the way up to full administrative control of the box. That climb is the whole room: it is what keeps Wareville's power on, and it is the access McSkidy and Echo need to stay one step ahead of Techo.

### 🎯 Learning Objectives

- What **privilege escalation** is, and why a low-privilege foothold isn't the same as controlling a machine
- How trusted, privileged Linux components can become the route to root
- How to **enumerate** a machine to find and confirm a weakness before exploiting it
- How to escalate from an ordinary user to root, verify it, and understand the defense

### 🖥️ Deploy the Machine

Today we will use the AttackBox to log into the Lab VM. We will get the necessary SSH credentials for that.

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/408eabf2-db36-454c-a73f-1d3383ff318e" />

1. Press the green **Start Lab Machine** button. Give it a couple of minutes to boot. Once it is up, its IP address appears in the **Active machines** panel at the top of the page.
2. Press **Start AttackBox** to start the AttackBox, used to connect to the Lab Machine over SSH.

> [!NOTE]
> You do not need to type any commands yet; this task is your briefing. We will test a set of SSH credentials to connect to the target machine at the end of this task, but the real work on the target machine happens in **Task 3**.

Here is the question that drives everything from here. We have a foothold on Techo's box, but a foothold is not the same as owning it. So what exactly is that climb from ordinary user to full control, why does it work, and why does it matter so much to an attacker? That is where we go next.

### 🔐 Logging in to Your Remote Linux Computer

The command to use SSH to log in to our remote computer is simple. We need two things:

- The IP address of the remote computer
- The username and password for an account on that remote computer

```
Username     : bandit-hunter
Password     : CatchMeIfYouCan
SSH Command  : ssh bandit-hunter@MACHINE_IP
```

With the terminal open on the AttackBox, use the SSH client to log in.

<img width="2858" height="488" alt="image" src="https://github.com/user-attachments/assets/0426b425-cc67-4314-a888-9144cc57b4e6" />

> [!NOTE]
> The purpose of these steps in Task 1 is to confirm that you can use the provided SSH credentials to connect to the target machine; being able to connect is indispensable for Task 3.

Now that we are connected, any commands that we run will now run on the **remote computer** we have just logged into, not our own.

> [!TIP]
> A common cyber security feature is that when passwords are typed in, you cannot see them being entered. Just type the password and press Enter.

---

## Task 2 | From Foothold to root

What if the program you trust to safely become an administrator was itself the way in? And what if a flaw exactly like that sat hidden in the default install of every major Linux distribution for over a decade before anyone noticed?

That is not a hypothetical. In 2022, researchers disclosed **[PwnKit (CVE-2021-4034)](https://nvd.nist.gov/vuln/detail/CVE-2021-4034)**, a bug in `pkexec`, part of the [polkit](https://en.wikipedia.org/wiki/Polkit) toolkit, which ships by default on every major Linux distribution and quietly runs with full administrator power. Any ordinary user could turn it into complete control of the machine, and the flaw had been sitting there, in those default installs, since 2009. The danger was already on the box. Nobody had to break in. They just had to know it was there.

<img width="1800" height="1950" alt="image" src="https://github.com/user-attachments/assets/1b2633e3-9c48-4a7b-aef7-03127e286f3a" />

### 🪜 From Foothold to Ownership

As mentioned in the previous task, McSkidy already has a foothold on Techo's relay box: a working login as the low-privilege `bandit-hunter` account. That is a real achievement, but it is not the same as owning the machine. A foothold lets us run commands as **one ordinary user**. Ownership lets us read, change, or destroy anything on the system.

**[Privilege escalation](https://attack.mitre.org/tactics/TA0004/)** is the bridge between those two states: moving from a lower-permission account to a higher-permission one by abusing a flaw or a leftover misconfiguration. **Local privilege escalation**, the kind this room covers, means climbing that ladder on a machine we are already on.

That climb can go in two directions:

| Direction | Description |
| :--- | :--- |
| **Vertical** | Moving straight up, from an ordinary account to the admin account on the same machine |
| **Horizontal** | Moving sideways, from one ordinary user's account into a different account at the same permission level |

The access Techo is holding on `techo-relay` is root-level, not a peer account, so stopping him needs the **vertical** kind. At the top of that ladder sits **root**, the all-powerful Linux account. Root carries **user ID 0 (UID 0)**, and it can read, write, or run anything on the machine with no restrictions. Getting a shell as root is the whole game.

### 🔧 The SUID Mechanism

Most root compromises are not movie wizardry. They are somebody's forgotten shortcut. To see how one such shortcut works, consider a normal, necessary Linux feature: the **[SUID](https://en.wikipedia.org/wiki/Setuid) bit**.

Normally, a program runs with the privileges of the person who launched it. The SUID (set user ID) bit changes that: when set on a program, it runs with the privileges of the **file's owner** instead. You can spot it in a file listing:

```bash
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 68208 Mar 23  2024 /usr/bin/passwd
```

Look at the `s` where you would normally expect an `x`. That single letter means SUID is set. Because `/usr/bin/passwd` is owned by root, any user who runs it briefly gains root's power, just long enough to update their password file. This is deliberate and safe here. It becomes dangerous when a program with the SUID bit can be tricked into running arbitrary commands, because then anyone who runs it becomes root.

> [!TIP]
> **Try It Yourself:** look again at the permission string `-rwsr-xr-x`. A lowercase `s` means the SUID bit is set and the file is executable. What would a capital `S` in that same position tell you about whether the program can actually run?

### 🚪 When Trusted Tools Become the Way In

PwnKit is one named example. Another is **[Baron Samedit (CVE-2021-3156)](https://nvd.nist.gov/vuln/detail/CVE-2021-3156)**, disclosed in 2021. It abused the very command people trust to safely run things as an administrator: `sudo`. A flaw in how sudo parsed its arguments let almost any local user, even accounts with no special rights at all, become root without a password. Like PwnKit, it had been hiding for years inside a default, trusted component.

Notice the pattern across both. The route to root was not an exotic kernel exploit. It was a trusted, everyday tool with a hidden flaw. Attackers rarely break down walls; they find the door someone left unlocked. That is exactly the mindset we carry into Techo's box.

Because here is the thing about that relay box: it is running a specific, recent, critically flawed version of `sudo`, the same trusted tool Baron Samedit abused. In the next task, we get on the box and find it.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What is the name of the all-powerful Linux account, the one with user ID 0 that can read, write, or run anything on the machine? | `root` |
| 2 | The Baron Samedit flaw abused the very command people trust to safely run things as an administrator. What is that command? | `sudo` |
| 3 | When the SUID bit is set on a program, it runs with the privileges of the file's ___, not the person who launched it. | `Owner` |
| 4 | Moving straight up from an ordinary account to the admin account, rather than sideways into another account at the same permission level, is called ___ privilege escalation. | `Vertical` |

---

## Task 3 | Finding the Weakness

Techo's relay box runs `sudo`, the same trusted tool Baron Samedit abused back in Task 2. That alone is unremarkable; almost every Linux distribution ships sudo. The problem is the specific build. This box ships a version carrying a flaw disclosed in 2025: **[CVE-2025-32463](https://nvd.nist.gov/vuln/detail/CVE-2025-32463)**.

> [!NOTE]
> It is scored a critical **9.3 / 10** by the CVE assigner, though [NVD's](https://nvd.nist.gov/vuln/detail/CVE-2025-32463) own analysts rate it **7.8 (High)**, because they judge that an attacker needs a local account first, which is exactly the position you are in.

Before McSkidy can climb, we need to get on the box, confirm exactly which sudo is installed, and understand precisely why that one version number hands out root. So this task is about **looking before leaping**.

### 🔎 Enumeration First, Exploitation Second

McSkidy already holds a foothold, and Task 2 laid out exactly why that is not the same as owning the box. The temptation for a beginner is to start firing exploits immediately. Experienced attackers do the opposite: they **enumerate** first, meaning they gather facts about the machine before touching anything. You cannot pick the right key until you know the shape of the lock.

The first question any attacker asks is *"who am I right now?"* The `id` command answers it.

```bash
bandit-hunter@techo-relay:~$ id
uid=1001(bandit-hunter) gid=1001(bandit-hunter) groups=1001(bandit-hunter)
```

We are user ID `1001`, an ordinary account. No special groups, and critically, **no sudo group membership**. Keep that fact in mind; it becomes the punchline shortly.

### 🔢 Reading the Sudo Version

Now for the fact this whole room turns on: the version number of `sudo`.

```bash
sudo --version
```

```bash
Sudo version 1.9.15p5
```

The first line is the one that matters. `1.9.15p5` sits inside the vulnerable range for [CVE-2025-32463](https://www.sudo.ws/security/advisories/chroot_bug/), the flaw that affects sudo releases **1.9.14 through 1.9.17**. A single number is the difference between a hardened box and a wide-open one.

Let's also check what commands this account is allowed to run as root:

```bash
sudo -l
```

```bash
[sudo] password for bandit-hunter:
Sorry, user bandit-hunter may not run sudo on techo-relay.
```

Read that carefully. `bandit-hunter` is not permitted to run anything through sudo. On an ordinary box, this line means the account is a dead end for sudo abuse. Here, it does not, and understanding why is the heart of the vulnerability.

### 🧠 Why CVE-2025-32463 Hands Out Root

Picture sudo as a security guard checking ID at a restricted door. This particular guard has a bad habit: he starts reading your paperwork while you are still walking through the doorway, before he has actually confirmed you are allowed in. Hand him a stack of paperwork you wrote yourself, with an instruction buried inside that reads *"give this person the master key,"* and because he is still holding that key while he reads, he follows the instruction before he ever reaches the part where he should have turned you away. That ordering mistake, checking too late, is exactly what CVE-2025-32463 abuses.

> 📚 **Fact:** `sudo` is itself a [SUID-root binary](https://en.wikipedia.org/wiki/Setuid). It is owned by root and carries the set user ID bit, which is exactly why a flaw in sudo's own logic can hand out root access. The bug is in sudo's own decision-making, not in a file left lying around.

The abused option is `--chroot`, short form `-R`. Normally `--chroot` tells sudo to treat a named directory as the fake root of the filesystem. The flaw is one of **ordering**: sudo resolves paths inside that user-controlled fake root **before** it checks the sudoers policy that should authorize the request.

> [!IMPORTANT]
> That ordering mistake is everything. An attacker builds a fake root directory, then plants a malicious `nsswitch.conf` inside it. That file normally lives in `/etc` and tells the system where to look up users, groups, and hosts. The rogue copy points those lookups at an attacker-supplied shared object. When sudo resolves paths against the fake root, it loads that library as root and runs the attacker's code. **No sudoers entry required**, which is why the `sudo -l` refusal above is irrelevant.

### 🩹 The Fix and the Defense

The sudo maintainers patched this in release **[1.9.17p1](https://www.sudo.ws/security/advisories/chroot_bug/)**. Upgrading past the vulnerable range closes the flaw outright. Alongside patching, **least privilege** is the standing defense: keep accounts and options trimmed to only what is genuinely needed, so a single logic bug has less to grab.

> [!TIP]
> **Try It Yourself:** before moving on, run `sudo --help` and look for the `-R` option in the output. Which long-form option name does it map to, and does that match the option CVE-2025-32463 abuses?

Let's step back and look at what we just did. We logged in, asked who we were, read the version, and checked our permissions, all before considering any exploit. That order is the transferable pattern: **enumeration narrows an infinite space of "what could I try" down to a single confirmed weakness.** We now know the box runs vulnerable sudo 1.9.15p5, we know the `--chroot` option is the door, and we know exactly how the malicious `nsswitch.conf` turns that door into a root shell.

Everything is confirmed and understood. In the next task, we actually run the climb, watch the prompt turn into a root shell, and read the flag that gives McSkidy and Echo the access they need to corner Techo.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Log in as bandit-hunter over SSH and run `sudo --version`. What sudo version is installed on Techo's box? | `1.9.15p5` |
| 2 | Which sudo command-line option does CVE-2025-32463 abuse to escalate to root? | `--chroot` |
| 3 | The exploit places a malicious configuration file inside the fake root directory so that sudo loads an attacker-supplied library as root. What is the filename of that configuration file? | `nsswitch.conf` |
| 4 | Which sudo release fixed CVE-2025-32463, and is therefore the version you would upgrade to in order to defend against it? | `1.9.17p1` |

---

## Task 4 | The Climb

Everything is in place. We have the foothold, logged in as `bandit-hunter` on Techo's relay box. We confirmed in the previous task that it runs sudo `1.9.15p5`, squarely inside the vulnerable range for CVE-2025-32463. We understand the trick: the `--chroot` option resolves paths inside a fake root we control, so sudo can be steered into loading a library we wrote as root, even though `bandit-hunter` is not in the sudoers file. All that theory has been building to one moment. It is time to run the climb and watch the prompt change.

### 🧰 Meet the Exploit

Rather than type a dozen fragile commands by hand, Echo left two files in the home directory:

| File | Purpose |
| :--- | :--- |
| `library.c` | Source for a rogue shared object |
| `exploit.sh` | The driver script that builds the trap and pulls the trigger |

> [!TIP]
> You can check the contents of these two files with an editor such as `nano`, for example `nano library.c` and `nano exploit.sh`. Exit `nano` by pressing `Ctrl + X`.

**`library.c`** is short on purpose. Its only job is one function marked as a **constructor**, meaning it runs automatically the instant the library is loaded, before any other code gets a chance to run. That function calls `setreuid(0,0)` and `setregid(0,0)` to become root, then launches `/bin/bash`.

**`exploit.sh`** stages the trap around it:

| Step | Action |
| :-: | :--- |
| 1 | Creates a scratch directory and builds a fake root inside it, copying `/etc/group` in so group lookups keep resolving normally |
| 2 | Plants a malicious `nsswitch.conf` in that fake root, telling the system to look up passwords from a directory we own |
| 3 | Compiles `library.c` into a rogue shared object named to match that lookup |
| 4 | Fires the trigger: `sudo -R woot woot`, pointing sudo's chroot resolution at our fake root so it loads the rogue library, and its constructor runs with root's privileges |

In technical terms, the script turns the path-resolution-before-policy-check flaw from Task 3 into a working exploit: sudo reads our config, loads our code, and never once checks whether `bandit-hunter` was allowed to run anything.

### ▶️ Running the Exploit

Make sure you are still connected over SSH as `bandit-hunter`. From the home directory, run the script:

```bash
bandit-hunter@techo-relay:~$ cd ~
bandit-hunter@techo-relay:~$ ./exploit.sh
root@techo-relay:/#
```

Watch the prompt. It changed. The `$` that marks an ordinary user became a `#`, and the username in front of it is now `root`. That single character is the whole point of privilege escalation. We walked onto this box as a low-privilege user, and now we are standing at a root shell.

### ✅ Confirming Root and Capturing the Flag

Never trust a changed prompt alone; confirm it. Run the same enumeration command used in Task 3, and compare the output:

```bash
root@techo-relay:/# id
uid=0(root) gid=0(root) groups=0(root),1001(bandit-hunter)
```

In Task 3, `id` returned `uid=1001(bandit-hunter)`. Now it reads `uid=0(root)`, with `bandit-hunter`'s old group trailing along as a supplementary group. UID 0 is the all-powerful account defined in Task 2, and we are it. That means we can read files that were locked to root, including the one Techo hid.

```bash
root@techo-relay:/# cat /root/flag.txt
```

That flag is the proof McSkidy and Echo needed. Root on Techo's relay box means full control: the grid override Techo planted here is theirs to reverse, and they can read what he staged, trace where he went next, and stay, at last, one step ahead.

<img width="1631" height="401" alt="image" src="https://github.com/user-attachments/assets/8d4e1bad-1aba-4b81-8a0b-286019c3c837" />

### 🧭 What We Just Did

Let's step back and name the pattern:

> **Enumerate → Understand → Exploit → Verify.**

We enumerated the machine, identified a trusted, privileged component running a vulnerable version, understood exactly why the flaw grants root, then triggered it and confirmed the win. The specific vulnerability changes from box to box, but that order does not. Understanding the flaw before running it is what separates an operator from someone blindly pasting a script.

And the defense is just as clear. CVE-2025-32463 was fixed in sudo `1.9.17p1`, so patching sudo closes this exact door. More broadly, **least privilege** is what keeps a single foothold from becoming a full takeover: had Techo's box been patched and hardened, this climb would have stopped at the foothold.

That is the room. McSkidy and Echo hold root, Wareville's lights are back on, and the final stand can continue. Well done.

### 🧾 All Answers at a Glance

| # | Task | Question | Answer |
| :-: | :--- | :--- | :--- |
| 1 | Task 2 | Name of the all-powerful Linux account (UID 0)? | `root` |
| 2 | Task 2 | Command abused by the Baron Samedit flaw? | `sudo` |
| 3 | Task 2 | SUID runs with the privileges of the file's ___? | `Owner` |
| 4 | Task 2 | Ordinary account to admin account on the same machine is ___ privilege escalation? | `Vertical` |
| 5 | Task 3 | Sudo version installed on Techo's box? | `1.9.15p5` |
| 6 | Task 3 | Sudo option abused by CVE-2025-32463? | `--chroot` |
| 7 | Task 3 | Malicious configuration file planted in the fake root? | `nsswitch.conf` |
| 8 | Task 3 | Sudo release that fixed CVE-2025-32463? | `1.9.17p1` |

---

## 🔖 Quick Reference

| Goal | Command |
| :--- | :--- |
| Log in over SSH | `ssh <user>@<ip>` |
| Confirm current identity | `id` |
| Check the installed sudo version | `sudo --version` |
| Check what the account can run as root | `sudo -l` |
| Read or edit a file | `nano <file>` (exit with `Ctrl + X`) |
| List file permissions (spot SUID) | `ls -l <file>` (look for `s` in place of `x`) |
| Run the privilege-escalation exploit | `./exploit.sh` |
| Read the root flag after escalation | `cat /root/flag.txt` |

| Pattern to remember | Meaning |
| :--- | :--- |
| **Enumerate → Understand → Exploit → Verify** | The transferable order behind every privilege escalation, whatever the specific CVE |
| **Least privilege** | Keep accounts and options trimmed to only what is genuinely needed |

---

## 📚 References

### 🧠 Vulnerabilities Mentioned

| CVE | Name | Component | Link |
| :--- | :--- | :--- | :--- |
| CVE-2021-4034 | PwnKit | `pkexec` / polkit | [NVD](https://nvd.nist.gov/vuln/detail/CVE-2021-4034) |
| CVE-2021-3156 | Baron Samedit | `sudo` | [NVD](https://nvd.nist.gov/vuln/detail/CVE-2021-3156) |
| CVE-2025-32463 | Sudo chroot flaw | `sudo --chroot` | [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-32463) · [Official sudo advisory](https://www.sudo.ws/security/advisories/chroot_bug/) |

### 🧠 Concepts

| Topic | Link |
| :--- | :--- |
| Privilege escalation (MITRE ATT&CK tactic) | [attack.mitre.org](https://attack.mitre.org/tactics/TA0004/) |
| Setuid (SUID) | [Wikipedia](https://en.wikipedia.org/wiki/Setuid) |
| Polkit | [Wikipedia](https://en.wikipedia.org/wiki/Polkit) |
| Principle of least privilege | [Wikipedia](https://en.wikipedia.org/wiki/Principle_of_least_privilege) |
