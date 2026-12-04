# Gone Phishing | TryHackMe | AoC 2026

<img width="1920" height="652" alt="image" src="https://github.com/user-attachments/assets/8fc0f4fa-505c-4d82-a9d6-54e9bf2a030e" />

**Lab URL:** [Gone Phishing | Advent of Cyber 2026](https://tryhackme.com/room/phishing-aoc2026-o2380uhfet)

---

## Table of Contents

- [Task 1 | Home Alone in Wareville](#task-1--home-alone-in-wareville)
- [Task 2 | Why Phishing Works](#task-2--why-phishing-works)
- [Task 3 | Reading the Red Flag](#task-3--reading-the-red-flag)
- [Task 4 | Verdict](#task-4--verdict)

---

## Task 1 | Home Alone in Wareville

<img width="2880" height="450" alt="image" src="https://github.com/user-attachments/assets/5b6b2cd2-3e3c-46f3-9d7f-2c18e84667d3" />

McSkidy wakes up on December 1st, pours her coffee, and looks out of the window. Something is wrong. The street outside her house is empty. Not quiet-morning empty, but nobody-anywhere empty. No cars, no neighbors scraping frost off windshields, no lights in the houses across the road. The whole of Wareville looks like everyone packed up and left in the night.

Then her SOC hall starts screaming.

### A Deserted Town

McSkidy runs the security operations center for TBFC, whose headquarters sit on `wareville.thm`. She is, on most days, the town's one-woman defense team. This morning she is something else entirely: the only person left. Every monitor on her wall is lit up with the same alert, malicious traffic hammering the town's systems, and there is nobody around to help her deal with it.

So where did everyone go? The answer sat in every inbox in town the day before. An email, personalized to each recipient, offering something no one wanted to refuse: a fully paid December off, courtesy of your employer. Take the whole holiday season. Enjoy it. You have earned it.

Every resident of Wareville read that email. Every resident believed it. And every resident, from the bank tellers to the hospital staff to the local police, packed a bag and left town. Everyone did exactly what the email asked.

Everyone except McSkidy.

### One Email, One Empty Town

Here is the part worth sitting with for a moment. This was not a break-in. Nobody smashed a firewall or cracked a password to empty Wareville. There was no clever piece of code that forced anyone out of their home. There was just a message, and a town full of ordinary people who trusted it.

That message was a **phishing email**, and phishing is the reason we are here. It is not a problem that only lands on giant corporations or important people. It arrives in the inboxes of regular people going about a normal day, and it works precisely because those people are busy, trusting, and human.

### Learning Objectives

Over the next few tasks, we will learn what phishing actually is, why it fools almost everyone it reaches, and how to spot it with nothing more than your own eyes. By the end, you will sit in McSkidy's chair and work the very inbox that emptied the town.

> 📚 **Related rooms:** [Phishing Analysis Fundamentals](https://tryhackme.com/room/phishingemails1tryoe) (email headers and bodies) and [Phishing Emails in Action](https://tryhackme.com/room/phishingemails2rytmuv) (real phishing samples).

---

## Task 2 | Why Phishing Works

Between 2013 and 2015, Google and Facebook wired more than 120 million dollars to a man in Lithuania. He never touched their firewalls or their security teams. He registered a company in Latvia under the same name as Quanta Computer, a real hardware supplier both firms already paid millions to, then emailed invoices to the staff who paid that supplier's bills, backed by forged contracts and letters carrying counterfeit corporate stamps. The paperwork looked expected, so it got paid. If a routine payment request can walk past two of the most defended companies on the planet, what chance did an ordinary resident of Wareville ever have?

That is the question we left hanging at the end of Task 1. McSkidy woke to a deserted town because a single email persuaded almost everyone to pack up and leave. Not because anyone was careless, and not because the town's computers were broken into. The email worked the same way the fake invoices worked on Google and Facebook. It talked its way past people. Let's see how.

### Phishing Is Persuasion, Not Hacking

**Phishing** is a scam delivered electronically, usually by email, that tricks a person into doing something the attacker wants: clicking a link, typing a password, or approving a payment. The important word is *person*. Phishing does not defeat a firewall or crack any code. It defeats a busy, trusting human.

That makes phishing a form of **social engineering**, the art of manipulating people rather than machines. Consider a con artist in a hotel lobby wearing a maintenance uniform. No lock is picked; the uniform simply persuades staff to hold the door. Put plainly, the attacker targets human judgment, because a person can be talked into opening a door that no software flaw would ever open.

### The Levers That Moved a Whole Town

Convincing emails pull on predictable psychological levers. The Wareville email pulled three at once.

- **Authority:** it claimed to come from the reader's own employer. We tend to comply with requests that appear to come from someone in charge.
- **A tempting offer:** a fully paid December off. A generous, unexpected gift lowers our guard and makes us want the message to be real.
- **Urgency:** act now, before the offer disappears. Time pressure pushes people to react instead of pause and check.

Stack authority, reward, and urgency together and even a careful reader feels the pull. The residents of Wareville were not foolish. They were human, and the email was engineered for exactly that.

### Why Scale No Longer Gives It Away

For years, the giveaway of a mass scam was sameness. The same clumsy email hit thousands of inboxes, so you could recognize it. Artificial intelligence has erased that tell. An attacker can now generate thousands of unique, personalized variants in one campaign, each addressed to the right name and employer. That is how one operation reached every inbox in Wareville at once, and why scale is no longer a reliable clue.

Every campaign follows the same short lifecycle:

**Pick a target → Craft the lure → Send it at scale → Exploit the click → Cash out**

But first, one question. How could a single email convince an entire town, every last resident, to pack up and leave? That is exactly where we begin in the next task.

### The Prize Email

Click the **You've won a prize!** button at the top of this task. Does this email appear legitimate?

<img width="600" height="508" alt="image" src="https://github.com/user-attachments/assets/0d65d8ea-f180-4d0d-9448-4ef1973e51b5" />

Exclamation mark to get the reader's attention.

There is technology working in the background to catch fakes: spam filters and email checks that quietly reject a lot of bad mail. It is not perfect, and polished AI-written phishing slips through. Consequently, **the reader is the last line of defense**.

> **Try It Yourself:** Re-read the three levers above, then look again at the Wareville lure: *"In recognition of everything the team has achieved this year, Wareville is giving you the entire December off, fully paid!"* Which single lever does this sentence pull?

McSkidy was that last line of defense, and she held it. She did not click, because she knew what to look for. In the next task, we will learn the exact signals she used, the concrete red flags that separate a genuine email from a convincing fake.

### Questions and Answers

**Q1:** Phishing tricks a person into acting rather than breaking into software. What is the general category of attack this makes it?

**Ans:** `social engineering`

**Q2:** The Wareville email pushes readers to act before the offer disappears. Which persuasion lever does that time pressure create?

**Ans:** `urgency`

**Q3:** The Google and Facebook fraud reached the staff who paid the invoices, never the security teams. Phishing therefore targets ______ rather than machines?

**Ans:** `people`

---

## Task 3 | Reading the Red Flag

In March 2016, a senior staffer on a [US presidential campaign opened an email](https://edition.cnn.com/us/2016-presidential-campaign-hacking-fast-facts) that looked like a routine Google security alert. It warned that someone had used his password and urged him to change it right away through the button in the message. The email was spotted. It was forwarded to the campaign's own help desk, which replied that the email was legitimate. The aide who wrote that reply later said he had meant to type *illegitimate*. On that clearance the button was clicked, a password went into a lookalike login page, and those private Gmail messages ended up published for the world to read. The check happened; it just went to the wrong answer. The attackers did not break Google. They persuaded a busy person to hand over the key.

That whole disaster came down to signals that were sitting in plain sight. In this task, we turn the persuasion levers from the previous task into a checklist you can actually run with your own eyes.

### From Persuasion Levers to Red Flags

In the previous task we saw that phishing works by pulling on authority, a tempting offer, and urgency. Those levers leave fingerprints. When an attacker fakes your employer, rushes you, and dangles a prize, the message has to cut corners somewhere. Those corners are the **red flags**. Learn the five below and you can read a phish the way McSkidy did.

**1. Real sender versus display name.** The friendly name at the top of an email is just a label the sender chooses. Anyone can set their display name to `TBFC HR`. What matters is the real address hiding behind it. On most mail apps you tap or click the name to expand the true address. If the label says TBFC but the address is a stranger, that mismatch is your first flag.

**2. Lookalike domains.** Attackers register domains that resemble the real one at a glance. Compare `wareville.thm` against `wareviIle.thm`, which swaps the lowercase `l` for a capital `I`. Others add words, like `wareville-hr.thm`, or drop a letter, like `warevile.thm`. These are lookalike domains, built to survive a quick glance and fail a careful one.

**3. Masked links.** The blue text you see is not necessarily the address you visit. A button reading "Confirm my holiday" can point anywhere.

**4. Urgency and pressure.** "Act today or lose your paid December off." Real organizations rarely demand that you act in the next five minutes. Pressure is designed to stop you from thinking.

**5. Generic greetings.** "Dear Customer" instead of your name often means the same message went to thousands of people at once.

> ⚠️ **Note:** One old rule no longer holds. People used to say bad spelling gives a scam away. Today attackers use AI to write flawless, personalized messages, so **good grammar is no longer proof that an email is safe**.

### Checking a Link Before You Click

The single most useful habit is checking where a link really goes without visiting it.

- **Desktop:** **hover** your mouse over the link and read the true destination in the bottom corner of the browser.
- **Phone:** press and hold (a long-press) to preview the same address in a popup.

If the preview shows a domain that does not match the text you were promised, do not click. And if a request is unexpected, confirm it through a second channel: call a number you already trust rather than any contact detail inside the suspicious message.

Let's step back. Notice the order we worked in. We read the sender before trusting the name, checked the domain for lookalikes, previewed the link before clicking, and treated urgency as a reason to slow down rather than speed up. That sequence, **verify the source, then verify the destination, then verify the request**, transfers to any suspicious message, in any inbox, on any device.

One of those five checks would have caught the 2016 alert on its own. The sender address looked like Google's, the greeting used his first name, and the grammar was clean. The link was the tell: the button pointed at a shortened `bit.ly` address, and no genuine Google security alert sends you to a link shortener. When four signals look fine, the fifth still decides it. In the next task, you sit in McSkidy's chair and run all five against a live Wareville inbox, one email at a time.

> 📚 **Want to go deeper?** [Phishing Analysis Fundamentals](https://tryhackme.com/room/phishingemails1tryoe) covers how to read email headers, and [Phishing Emails in Action](https://tryhackme.com/room/phishingemails2rytmuv) walks through real phishing samples.

### Questions and Answers

**Q1:** On a desktop, what action lets you preview a link's true destination without clicking it?

**Ans:** `hover`

**Q2:** An email's display name reads `TBFC HR`, but the real address ends in `@wareviIle.thm` with a capital I (`I`) where the lowercase l (`l`) should be used instead. What kind of deceptive domain is this?

**Ans:** `lookalike domain`

**Q3:** You get an unexpected, urgent request that claims to be from your employer. Before acting, you should confirm it through a separate, known-good route. What is this route called?

**Ans:** `second channel`

---

## Task 4 | Verdict

Open the Wareville inbox with the `View Site` button at the top of this task.

The whole town read the same email you are about to read. Every resident of Wareville opened it, believed it, and packed for a paid December off. McSkidy read it too. She sat in the same SOC hall you are about to sit in, ran the same five checks, and stayed. Now the chair is yours. The inbox that emptied Wareville is waiting, one email at a time, and this time someone is reading it who knows what to look for.

### Sit in McSkidy's Chair

Open the Wareville inbox linked at the top of this task. You will work through a stack of messages, each one landing in front of you the way it landed in front of every person who left. For every message, do exactly what we practiced in Task 3, in order:

1. Expand the sender and read the **real address**, not the friendly display name.
2. **Hover** the link, or long-press it on mobile, to reveal where it truly goes.
3. Weigh the **greeting, the urgency, and the offer**.
4. Make the call: **real or phishing**.

The moment you answer, the inbox reveals the red flags hiding in that message and explains the verdict. This is the feedback loop that turns five rules into instinct. A wrong call is not a failure; it is the cheapest lesson you will ever get, because the only thing at stake here is a score, not your accounts.

### Not Everything Is a Trap

Watch for one twist. Not every alarming email is a scam. A genuine message can still shout at you, use a scary subject line, and demand quick action, and it can still be completely real. A polished, well-written message with perfect grammar can still be a fake. A lookalike domain or a mismatched link gives most scams away long before the tone or the spelling ever will. Some phishing arrives from a real, correct address, because the sender's own mailbox was stolen first, so an unexpected request still needs a second channel even when the sender and the link both check out. **Judge the sender and the destination, not the mood.**

Clear the pass threshold and the inbox hands you your flag on screen. That flag is proof that you can now do by eye what saved McSkidy while the rest of the town could not.

### The One Habit to Keep

Let's step back and name the pattern you just drilled. **Verify the source, verify the destination, then verify the request**, and when anything fails that check, do not click. Report it and confirm through a second channel you already trust. That order matters because the sender and the link expose most scams before the story ever gets a chance to persuade you.

McSkidy was the town's last line of defense, and the line held. The technology in the background catches a great deal, but it is not perfect, so the reader always ends up being the final check. From here on, that reader is you. Report before you click, and you become the person the scam cannot reach.

### Questions and Answers

**Q1:** What is the flag the Wareville inbox reveals once you clear the pass threshold?

**Ans:** `THM{wareville_mcskidy_last_line_of_defense}`

---

## Key Takeaways

- Phishing is **social engineering**: it targets people, not machines.
- Attackers pull three levers: **authority, a tempting offer, and urgency**.
- Run the five checks: **sender, lookalike domain, masked link, urgency, greeting**.
- **Hover** (or long-press) links before clicking, and confirm unexpected requests through a **second channel**.
- Good grammar is **not** proof an email is safe, and a scary-sounding email is not always fake.
