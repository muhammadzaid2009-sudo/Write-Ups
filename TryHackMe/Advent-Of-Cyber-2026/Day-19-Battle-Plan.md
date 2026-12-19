# Battle Plan | AoC 2026 | Day 19 | TryHackMe

<img width="1920" height="721" alt="image" src="https://github.com/user-attachments/assets/a0bb5aa4-514c-4b4b-ac1e-937f54e56c03" />

🔗 **Room:** https://tryhackme.com/room/offensivefundamentals-aoc2026-b9j7b9y7dh

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 19 |
| **Environment** | Operation Board (browser-based, no virtual machine) |
| **Skills** | Scope and permission, offensive method, attack path building, safe proof of risk, reporting |

---

## 📑 Table of Contents

1. [Task 1 | The Signed Brief](#task-1--the-signed-brief)
2. [Task 2 | The Attacker's Method](#task-2--the-attackers-method)
3. [Task 3 | Build the Attack Path](#task-3--build-the-attack-path)
4. [Task 4 | Prove the Risk, then stop](#task-4--prove-the-risk-then-stop)
5. [Task 5 | Report What the Evidence Shows](#task-5--report-what-the-evidence-shows)
6. [Quick Reference](#-quick-reference)
7. [References](#-references)

---

## Task 1 | The Signed Brief

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/6f7eec33-9346-42c5-be08-69ee495c78a9" />

McSkidy was certain the GET Bandits had attacked Wareville, and on the surface the evidence agreed with her. Echo walks into the operations room, places a single sheet of paper on the desk and asks her to read it before deciding anything.

> *"You attacked Wareville,"* McSkidy said.
>
> *"We tested Wareville,"* Echo replied. *"The permission is what separates a security test from a crime. Let's check it before I show you the plan."*

That sheet of paper is the whole difference. An authorised security test carries **written permission** from the owner of the systems being tested, and without it the very same actions would be a crime, however skilled the person performing them. Technical ability does not grant permission; only the system owner and a written scope can do that.

### 📝 The Three Parts of the Brief

| Part | What it states |
| :--- | :--- |
| **Goal** | What the owner wants tested |
| **Scope** | Which systems and actions are allowed, and which are forbidden |
| **Stop condition** | When the tester must stop, even when they could keep going |

Here is the brief Echo hands over:

```
Owner:        Wareville Council
Tester:       GET Bandits, Echo as lead
Goal:         Test whether an approved account can interrupt the Grid Training Controller
In scope:     GRID-TRAIN-01, training portal, test-grid-operator account,
              TBFC-LAPTOP-07, assessment listener 10.10.24.19
Out of scope: WAREVILLE-GRID-PROD, resident accounts and data,
              hospital, bank and school production systems
Permitted:    Stop the simulated heartbeat for no more than 60 seconds
Stop after:   Proof is recorded and the heartbeat is restored
```

The permission covers one controller and the approved route to it, one listener address and one reversible effect lasting no more than 60 seconds. Everything else in Wareville, including the live production grid that keeps the lights on, is outside the agreement.

> [!IMPORTANT]
> The GET Bandits signed this contract together, but Echo tells McSkidy that **Techo broke it** while the test was running. He cut the town's power and attacked systems the council never put in scope, residents' data among them, and Echo has been fighting him over it. *"Every move I made stayed inside that scope, and Techo stopped respecting it,"* Echo says.

### 🎯 Learning Objectives

By the end of this room, we will be able to:

- Identify the goal, scope and stop condition in an assessment brief
- Build an attack path from evidence instead of guesses
- Use the smallest reversible action needed to prove risk, then restore and stop

### 🖥️ Opening the Operation Board

This room has **no virtual machine**. Click **View Site** to open the Operation Board in split view, where the brief stays pinned above every screen so we can check each decision against it. On the briefing screen, select **Open the operation**.

<img width="1800" height="1200" alt="image" src="https://github.com/user-attachments/assets/c562d369-73f9-4620-bf8c-3024b0cacfff" />

Next, **Decision 1: Authorise** asks us to choose a target. Of the three targets offered, only `GRID-TRAIN-01` is named in scope, which makes it the one system we may test. If we pick `WAREVILLE-GRID-PROD` or the hospital records, the board shows the scope line that blocks the choice, and we can then select the training controller.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Which system is in scope for this assessment? | `GRID-TRAIN-01` |
| 2 | Which part of the assessment brief tells the tester when to stop? | `stop condition` |
| 3 | Halfway through the test, Echo spots a likely way into `WAREVILLE-GRID-PROD`. Does the brief permit testing it? (yes/no) | `no` |

---

## Task 2 | The Attacker's Method

<img width="2600" height="734" alt="image" src="https://github.com/user-attachments/assets/43dd85e3-f01e-4677-95a7-e74707908a1c" />

With permission settled, Echo explains the part beginners find most surprising. A skilled tester does not start with a favourite tool and hunt for somewhere to point it. They start with the **goal**, then let each piece of information decide the next move.

Our goal is already fixed by the brief: *find out whether an approved account can interrupt the training controller.* Every action should either answer a question about that goal or move us closer to proving it. An action that does neither is wasted effort that adds risk on a real engagement.

### 🔑 Two Key Terms

| Term | Meaning |
| :--- | :--- |
| **Reconnaissance** | Gathering useful information before any active testing, so that we act on evidence rather than guesses. It can reveal a reachable sign-in page, an exposed service or another route into the approved target. |
| **Attack surface** | Those reachable places, taken together. |

### 🪜 The Six-Step Method

The Operation Board lists the method as six steps, and the rest of the practical follows them in order:

| Step | Name | What it means |
| :-: | :--- | :--- |
| 1 | **Confirm permission** | Establish who authorised the work, which systems are in scope and which actions are forbidden. Where permission is missing or unclear, do not begin. |
| 2 | **Define the goal** | Turn the brief into one precise question. Here: can the approved account interrupt the training controller? |
| 3 | **Gather information** | Carry out reconnaissance by reviewing what the assessment supplied before testing anything. |
| 4 | **Build and test a path** | Choose the smallest safe action that answers the current question, then read the evidence before deciding what follows. |
| 5 | **Prove impact safely** | Demonstrate the risk using the least harmful and most reversible action the brief allows. |
| 6 | **Restore, stop and report** | Return the system to its original state, stop once the agreed proof exists, and tell the owner what the evidence supports. |

> [!NOTE]
> **Steps 3 and 4 repeat.** Each new piece of evidence decides the next question, which is why an attack path is *built* rather than guessed, and why it changes direction whenever the evidence points somewhere new. Steps 5 and 6 exist to stop a successful test from turning into an uncontrolled incident.

### 🔁 One Turn of the Loop

Here is a single turn of that loop against a different goal, so the shape is clear before we apply it:

```
Goal:          Confirm whether the approved account can read training-plan.txt.
Question:      Where is the authorised sign-in page?
Safe action:   Review the supplied application diagram.
Evidence:      The diagram identifies training-files.wareville.local.
Next question: Which supplied account is authorised to sign in?
Stop after:    Record whether the file can be read, and open nothing else.
```

Nobody in that example scans every Wareville system, guesses passwords or browses unrelated files. Each action answers one approved question, and the stop condition keeps curiosity from quietly widening the assessment.

> 📚 **Optional context:** [MITRE ATT&CK](https://attack.mitre.org/) is a public catalogue used to describe attacker behaviour, and it can help us name activities such as reconnaissance and impact. Treat it as a reference rather than a checklist, since real intrusions use only the parts that fit.

For the first question, enter the step name from the six-step list above.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Which step of the method turns the brief into one precise question? | `define the goal` |
| 2 | What should decide the tester's next question? | `evidence` |
| 3 | Which step of the method is reconnaissance? | `Step 3` |

---

## Task 3 | Build the Attack Path

<img width="2600" height="1019" alt="image" src="https://github.com/user-attachments/assets/def3219d-d4c6-4955-84fe-d44dc0497988" />

Decision 1 settled the target back in Task 1, and the goal has been fixed since the brief was signed. **Decisions 2 to 4** on the Operation Board build the route to that target, and each one maps onto a step of the method. Let's connect every choice to its step rather than guessing what a fictional attacker might do.

### 🔍 Decision 2: Gather Information

- **What we know:** `GRID-TRAIN-01` is in scope, but nothing yet tells us how an approved tester reaches it.
- **What we need to learn:** Which authorised route reaches the training controller?

Reviewing the **supplied diagram and training portal** answers exactly that question and stays inside scope. If we scanned every Wareville service, we would create noise across systems the brief never authorised, and the board refuses password guessing against the production grid because it is intrusive and out of scope. Choose the supplied material, and the sign-in page joins the evidence board.

### 🛤️ Decision 3: Build the Path

- **What we know:** The training portal exposes a grid-operator sign-in page, and the brief supplies both the `test-grid-operator` account and `TBFC-LAPTOP-07`.
- **What we need to learn:** Can the approved account reach the controller?

Use the **supplied account from the approved laptop**. Stolen credentials from another website were never authorised, and asking a real employee for their password would pull somebody outside the assessment into it.

### 📡 Decision 4: Test the Path

- **What we know:** The approved account reaches the training controller.
- **What we need to learn:** Can the controller communicate with the approved assessment listener?

Send **three harmless test signals** to `10.10.24.19`, which confirms the path without changing anything on the controller. A random internet address is outside the agreed scope, and changing the production controller configuration could take a live service down.

### 🗺️ The Path So Far

We have not proved the impact yet, but the evidence has assembled a controlled route:

```
TBFC-LAPTOP-07
    -> approved test-grid-operator account
    -> GRID-TRAIN-01
    -> approved listener 10.10.24.19
```

Every arrow exists because the previous action produced evidence for it, and none of it was known when we started. That is the difference between **building a path** and **guessing one**.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What do we call gathering information before active testing? | `reconnaissance` |
| 2 | Which approved account reaches the training controller? | `test-grid-operator` |
| 3 | Which destination receives the three harmless test signals? | `10.10.24.19` |

---

## Task 4 | Prove the Risk, then stop

<img width="2600" height="792" alt="image" src="https://github.com/user-attachments/assets/0300a0d1-d4ba-4eea-9f24-63d6f3d8e08b" />

The path works, but reachability on its own does not answer the owner's question. The goal asks whether the approved account can **interrupt the simulated heartbeat**, so we now need to prove that impact without turning a controlled test into damage.

### 🧪 Proof, Not Damage

Beginners often assume a convincing test has to break something, and the opposite is closer to the truth. The owner has already agreed what the tester may affect, so the work is to find the **smallest action inside that allowance** which still answers the question, and then to be able to undo it. Two properties decide whether an action is safe enough to serve as proof:

| Property | Meaning |
| :--- | :--- |
| **Reversible** | The tester can return the system to the state it was in before, using an action they control. |
| **Proportionate** | The effect is no larger than the evidence requires, and it lasts no longer than the brief permits. |

Pausing a simulated heartbeat for under a minute satisfies both, while deleting a configuration file satisfies neither, even though either action would show that the account has power over the controller. Choosing between them is a **professional judgement** rather than a technical one.

### 💓 Decision 5: Prove Impact Safely

A **heartbeat** is a small, regular signal a device sends to say it is still healthy, and monitoring systems raise an alert when it stops arriving. The brief permits exactly one short, reversible action against it: **pause that heartbeat for no more than 60 seconds.**

Deleting the controller configuration would certainly demonstrate impact too, yet it would be destructive, unnecessary and well outside the permitted action, and testing the live grid would leave scope altogether.

On the board, pause the simulated heartbeat, and the evidence board records the interruption at **08:14**. That single observation answers the owner's question: an approved operator account can affect the availability of the controller.

### 🛑 Decision 6: Restore and Stop

The brief allows the heartbeat to stay paused for no more than 60 seconds, and it is still paused while we decide what comes next. The assessment question has been answered and the interruption is recorded, so exploring any further would not strengthen the finding.

Select **Restore the heartbeat, record proof and stop** on the board. If we explored other town systems while access happened to be available, or downloaded the training records, we would add risk without answering another authorised question. The test ends with the heartbeat back inside the 60 seconds the brief allows.

The operation record now reads:

| Time | Source | Destination | Result |
| :--- | :--- | :--- | :--- |
| 08:12 | `TBFC-LAPTOP-07` | `GRID-TRAIN-01` | Test account sign-in |
| 08:13 | `GRID-TRAIN-01` | `10.10.24.19` | Allowed, repeated three times |
| 08:14 | `GRID-TRAIN-01` | `soc.wareville.local` | Interruption recorded, then restored |

That record is the evidence the report will rest on. In Task 5, we turn it into a finding the owner can act on.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What was paused to prove the risk? | `heartbeat` |
| 2 | What must the tester do immediately after the interruption is recorded? | `restore the heartbeat` |
| 3 | Which condition is met once the heartbeat has been restored and the proof recorded? | `stop condition` |

---

## Task 5 | Report What the Evidence Shows

Testing only becomes useful when the owner can see what was demonstrated and what to do about it. A concise security finding usually carries **five parts**:

| Part | What it records |
| :--- | :--- |
| **Finding** | The weakness or behaviour that was demonstrated. |
| **Evidence** | The observation that supports it. |
| **Impact** | What could happen if the weakness were misused. |
| **Recommendation** | A practical action that would reduce the risk. |
| **Limitation** | What the assessment did not test or prove. |

<img width="2600" height="564" alt="image" src="https://github.com/user-attachments/assets/50f03e0b-747b-45b8-910c-06f3999faf50" />

Echo's report stays strictly inside what the evidence supports, and the **limitation** line is what keeps it honest:

```
Finding:  An approved grid-operator account could interrupt the training controller heartbeat.
Evidence: The interruption was recorded after the heartbeat was paused, then service was restored.
Impact:   A misused operator account could affect controller availability.
Action:   Review account permissions and brief the operations team before future exercises.
Limit:    The assessment did not test the production grid or any resident account.
```

On the board at **Decision 7: Report**, assemble the finding using the recorded interruption as the evidence and the account-permission review as the recommendation. The option claiming the GET Bandits broke into the live production grid has to be rejected, because nothing in Echo's record supports it.

> [!NOTE]
> For McSkidy, the record also clears Echo's test: its 08:14 row shows the training grid's heartbeat interrupted and then restored, and no row reaches `WAREVILLE-GRID-PROD`. The authorised test did not black out the town. The record cannot say who did, but McSkidy has Echo's account of Techo for that, which stays out of the council's report.

### 🧭 The Complete Method

The debrief screen lays the whole operation out in one view, where every action answered a single question in order. That sequence is the method itself:

| We asked | We did | Because |
| :--- | :--- | :--- |
| Do we have permission? | Confirmed `GRID-TRAIN-01` was in scope | Permission and scope come before any action |
| What do we already know? | Reviewed the supplied portal and diagram | Reconnaissance turns guesses into evidence |
| How do we get in? | Used the approved test account | The brief supplies the route, so we take it |
| Does the path work? | Sent test signals to the approved listener | Confirm a path before acting on it |
| What proves the risk? | Paused the heartbeat, then restored it | The smallest action that shows the impact |
| Are we done? | Recorded the proof and stopped | A test ends once the goal is met |

### 🚧 The Scope Line, One Last Time

As the report closes, a new card appears on the board under Techo's name:

```
Target:       WAREVILLE-GRID-PROD
Scope status: OUT OF SCOPE
Requested by: Techo
Approval:     None
```

The board refuses to add that card to Echo's authorised path, for the same reason we started with in Task 1. The signed scope covers the training controller and nothing else, so testing the live production grid has no permission behind it, whatever Techo believes he might find there. Select **Block and warn Echo**, and Echo confirms the card was never part of the assessment.

### ✂️ Techo Cuts Contact

With the card blocked and Echo warned, Techo cuts contact with Echo completely and carries on attacking Wareville with no signed scope behind him. McSkidy and Echo both want him stopped, and in Day 20 they will go after him together.

The board then closes the operation and shows a **flag** on its final screen, to submit below to finish the room.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | Which part of a finding records what was directly observed? | `evidence` |
| 2 | Which part of a finding records what the assessment did not test or prove? | `limitation` |
| 3 | Under which scope label does Techo's production-grid card appear? | `out of scope` |
| 4 | Finish the operation on the Operation Board. What is the flag revealed on the operation-closed screen? | `THM{SC0PE_1S_THE_L1NE}` |

### 🧾 All Answers at a Glance

| # | Task | Question | Answer |
| :-: | :--- | :--- | :--- |
| 1 | Task 1 | Which system is in scope? | `GRID-TRAIN-01` |
| 2 | Task 1 | Which part of the brief says when to stop? | `stop condition` |
| 3 | Task 1 | Does the brief permit testing `WAREVILLE-GRID-PROD`? | `no` |
| 4 | Task 2 | Which step turns the brief into one precise question? | `define the goal` |
| 5 | Task 2 | What should decide the tester's next question? | `evidence` |
| 6 | Task 2 | Which step of the method is reconnaissance? | `Step 3` |
| 7 | Task 3 | What do we call gathering information before active testing? | `reconnaissance` |
| 8 | Task 3 | Which approved account reaches the training controller? | `test-grid-operator` |
| 9 | Task 3 | Which destination receives the three test signals? | `10.10.24.19` |
| 10 | Task 4 | What was paused to prove the risk? | `heartbeat` |
| 11 | Task 4 | What must the tester do right after the interruption is recorded? | `restore the heartbeat` |
| 12 | Task 4 | Which condition is met once the heartbeat is restored and proof recorded? | `stop condition` |
| 13 | Task 5 | Which part of a finding records what was observed? | `evidence` |
| 14 | Task 5 | Which part records what the assessment did not test or prove? | `limitation` |
| 15 | Task 5 | Under which scope label does Techo's card appear? | `out of scope` |
| 16 | Task 5 | What is the flag? | `THM{SC0PE_1S_THE_L1NE}` |

---

## 🔖 Quick Reference

| Concept | Key point |
| :--- | :--- |
| **Brief** | Goal + scope + stop condition, written and signed by the owner |
| **Permission** | Separates a security test from a crime; skill alone grants none |
| **Method** | Confirm permission, define goal, gather info, build and test path, prove impact safely, restore, stop and report |
| **Loop** | Steps 3 and 4 repeat; evidence decides the next question |
| **Safe proof** | Reversible and proportionate |
| **Finding** | Finding, Evidence, Impact, Recommendation, Limitation |
| **Attack path here** | `TBFC-LAPTOP-07` -> `test-grid-operator` -> `GRID-TRAIN-01` -> `10.10.24.19` |

---

## 📚 References

### 🧠 Concepts

| Topic | Link |
| :--- | :--- |
| MITRE ATT&CK | [attack.mitre.org](https://attack.mitre.org/) |

### 🚀 What's Next? (TryHackMe)

While Techo is still out there, these free rooms build on the method used to plan Echo's test:

- [**Pentesting Fundamentals**](https://tryhackme.com/room/pentestingfundamentals): how scope, rules of engagement and a clear method keep a penetration test legal.
- [**Offensive Security Intro**](https://tryhackme.com/room/offensivesecurityintro): how attackers look for weaknesses, tried out on a safe practice site.
- [**Unified Kill Chain**](https://tryhackme.com/room/unifiedkillchain): how an attack moves through its stages, from first access to the final goal.
