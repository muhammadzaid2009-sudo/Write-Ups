<div align="center">

# 🏠 Home (Page) Alone

**Advent of Cyber 2026 · Day 7 · TryHackMe**

<img width="1920" height="710" alt="Home (Page) Alone room banner" src="https://github.com/user-attachments/assets/ebd17deb-12e1-4cea-9f9b-59fbaba8afff" />

</div>

<br>

| | |
| :-- | :-- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 (Day 7) |
| **Room** | [Home (Page) Alone](https://tryhackme.com/room/webbasics-aoc2026-hap1rzb4an) |
| **Category** | Web basics · HTTP · Phishing investigation |
| **Tasks covered** | Task 1 (Introduction), Task 2 (How a Web Page Is Made), Task 3 (GET Bandits and their Sites) |

<br>

## 📖 Overview

With Wareville empty and McSkidy home alone, the investigation continues from Day 6, where an LLM was used to analyse the email that sent the town on holiday. Today the focus moves to the **suspicious URL inside that email**: `https://tbfc-holiday-2026.thm/confirm`.

By taking the page apart and learning how websites really work, we uncover who is behind the phishing campaign.

### 🎯 Learning objectives

- Learn the building blocks of a web page: **HTML, CSS, and JavaScript**.
- Explore how the **World Wide Web** works behind the scenes (DNS, HTTP).
- Investigate the URL and move closer to solving the AoC mystery.

Before moving on, the room asks you to review the questions on its connection card:

<img width="2880" height="450" alt="Task 1 introduction banner" src="https://github.com/user-attachments/assets/f89f1e17-583c-452b-95d2-ce580f96dcba" />

<img width="1800" height="1200" alt="Connection card with the room questions" src="https://github.com/user-attachments/assets/73143320-5f27-422c-831b-b7491803e868" />

<br>

## 🧱 Task 2 · How a Web Page Is Made

### The bait behind the holidays

The phishing email had a dual purpose: leave the town undefended with McSkidy home alone, and lure people into clicking `https://tbfc-holiday-2026.thm/confirm`. The attackers have already disabled access to the live site, but McSkidy saved a copy in the TBFC office, which is what we inspect.

<img width="1800" height="1050" alt="Saved copy of the phishing site" src="https://github.com/user-attachments/assets/b7f2cdbc-c384-43dd-86cf-e33af25ec0fe" />

### What the browser really sees

Open the site with the **View Site** button. It has three tabs:

1. **Page**: what the email recipients saw after clicking the link.
2. **Code**: the source the browser reads to build the page.
3. **Request**: kept for Task 3.

A browser builds every page from three pillars: **HTML**, **CSS**, and **JavaScript**.

### HTML

HTML (HyperText Markup Language) defines the **structure** of a page: text blocks, buttons, images, and more. Content is wrapped in tags such as `<h1>`, `<p>`, and `<img>` that tell the browser what each piece is. The simplest page (save it as `webpage.html` and open it in a browser):

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>AoC Website</title>
</head>
<body>
  <img src="https://tryhackme.com/img/favicon.png" width="100px">
  <h2>Welcome to Wareville!</h2>
  <p>
  This town is home to the places that keep the Christmas running:
  the town hall, harbour, power grid, TBFC office, and more.
  Don't forget to visit The Rusty Packet, our local pub!
  </p>
</body>
</html>
```

> [!NOTE]
> The whole page is wrapped in `<html>`, which holds two parts: `<head>` for styles and scripts, and `<body>` for what you actually see. A new paragraph goes inside the body.

### CSS

CSS (Cascading Style Sheets) defines the **style** of HTML elements: colours, fonts, sizes, alignment, and backgrounds. Instead of tags, CSS uses rules. For example, `h1 { color: red; }` turns every heading red. Rules go inside a `<style>` tag:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>AoC Website</title>
<style>
  body {
    /* #f0f4f8 is light-blue in hex */
    background-color: #f0f4f8;
    text-align: center;
    font-family: "Comic Sans MS", cursive;
    max-width: 600px;
    margin: 40px auto;
  }
  h2 {
    color: red;
  }
</style>
</head>
<body>
  <img src="https://tryhackme.com/img/favicon.png" width="100px">
  <h2>Welcome to Wareville!</h2>
  <p>
  This town is home to the places that keep the Christmas running:
  the town hall, harbour, power grid, TBFC office, and more.
  Don't forget to visit The Rusty Packet, our local pub!
  </p>
</body>
</html>
```

### JavaScript

JavaScript makes modern sites **interactive**: animations, pop-ups, sounds, and notifications. A simple phishing page like this one doesn't need it, but complex apps such as TryHackMe can't function without it.

### The site's purpose

When a user clicks **Confirm**, everything they entered is sent to the site's owners: the tools employees use, the security software installed, and their roles. The attackers are collecting as much confidential information about Wareville and TBFC as possible, preparing for an attack while McSkidy is home alone.

### ✅ Questions and answers

| # | Question | Answer |
| :-: | :-- | :-- |
| 1 | What language defines the structure of web pages and uses tags like `<p>`? | `HTML` |
| 2 | What is the hex value of the website's background? | `#fdf6e3` |
| 3 | What language can be used for web page animation and interactivity? | `JavaScript` |

<br>

## 🌐 Task 3 · GET Bandits and their Sites

### Meet the GET Bandits

The **GET Bandits**, a duo of green **Echo** and red **Techno**, specialise in web applications and cyber attacks. They are the prime suspects behind the phishing email, the website, and the whole operation. McSkidy has heard of them and even chatted with Echo before.

<img width="1800" height="1050" alt="GET Bandits Echo and Techno" src="https://github.com/user-attachments/assets/76c616a3-893f-4460-9181-a118e00ead7a" />

### Locating the website

Before it can receive any HTML or CSS, the browser has to find the site. This starts with **DNS resolution**: DNS translates human-readable domain names like `tbfc-holiday-2026.thm` into IP addresses like `10.10.87.42`. Machines only understand IP addresses, so this happens every time you open a website.

<img width="1221" height="642" alt="DNS resolution diagram" src="https://github.com/user-attachments/assets/e31c8c68-ccc7-4706-9494-71cde3377b6d" />

### Requests and responses

Once the IP is known, the browser connects and follows the rules of **HTTP** (Hypertext Transfer Protocol). It sends a request ("give me `/confirm`"), and the server answers with the HTML, CSS, and JavaScript for that page.

```mermaid
sequenceDiagram
    participant B as Browser
    participant D as DNS
    participant S as Web server
    B->>D: Where is tbfc-holiday-2026.thm?
    D-->>B: 10.10.87.42
    B->>S: HTTP GET /confirm
    S-->>B: 200 OK + HTML, CSS, JS
```

In summary:

1. You open the URL, such as `https://tbfc-holiday-2026.thm/confirm`.
2. The browser resolves `tbfc-holiday-2026.thm` to `10.10.87.42`.
3. The browser connects to that IP address.
4. The browser asks for the page in the URL: `/confirm`.
5. It makes the request via the `HTTP` protocol.
6. The website responds with the page content.

<img width="1800" height="2007" alt="Full request and response flow" src="https://github.com/user-attachments/assets/1dd7c1b3-714e-4412-b282-aa5d89ca616e" />

> [!NOTE]
> HTTPS is the secure version of HTTP. Requests and responses work the same way, but the traffic between you and the server is encrypted, so nobody can spy on it.

### Digging deeper into HTTP

When someone in Wareville opened the page, their browser made an HTTP **GET** request to the phishing server. Clicking **Claim My Gift** triggered a **POST** request that sent their data to the same server. Request methods tell the server what you want to do:

| Method | Used when you... |
| :-- | :-- |
| `GET` | simply open a page in the browser |
| `POST` | log in, submit a form, add a comment, etc. |
| `DELETE` | delete a comment, user, etc. |

<img width="1207" height="762" alt="HTTP request methods" src="https://github.com/user-attachments/assets/e817ac77-2350-4b9e-95f1-e1ff9b16819d" />

Along with the page and method, the browser sends **headers**, extra lines that describe the request. For example, the `User-Agent` header describes your browser and OS. The server replies with data, its own headers, and a **status code**: `200` means OK and `404` means Not Found. Status codes help show whether a login worked and are also useful for spotting attacks, as later days will show.

### Wrapping up

Back in the site from Task 2, open the third tab (**The Request**) and answer the questions below.

### ✅ Questions and answers

**Q1. What is the IP address of the malicious `tbfc-holiday-2026.thm` domain?**

<img width="1920" height="885" alt="Request tab showing the IP address" src="https://github.com/user-attachments/assets/9dd4386b-3d5c-4302-ac40-d04f51d00679" />

**Answer:** `10.10.87.42`

**Q2. What User-Agent header did the browser provide?**

<img width="1920" height="901" alt="Request tab showing the User-Agent header" src="https://github.com/user-attachments/assets/06d04290-9dd1-4fd6-b040-50f12693c70a" />

**Answer:** `Mozilla/5.0`

**Q3. What status code did the web server return?**

<img width="1920" height="421" alt="Request tab showing the status code" src="https://github.com/user-attachments/assets/f3ffd2b3-c9ca-4a80-8127-682e23e62642" />

**Answer:** `200`

<br>

## 🔑 Key findings

| Finding | Detail |
| :-- | :-- |
| Phishing URL | `https://tbfc-holiday-2026.thm/confirm` |
| Malicious server IP | `10.10.87.42` |
| Data harvested | Tools used, installed security software, and employee roles |
| Likely actors | The GET Bandits (Echo and Techno) |
| Request seen | `GET` to open the page, `POST` on "Claim My Gift", status `200` |

<br>

## 🧠 Lessons learned

- A phishing page is just **HTML, CSS, and JavaScript**; viewing its source shows exactly what it collects.
- **DNS** turns the domain into an IP address, and **HTTP** carries the request and response. Knowing both makes URLs and traffic easier to investigate.
- `GET` and `POST` tell you whether someone only viewed a page or actually **submitted data**.
- Headers like `User-Agent` and status codes such as `200` are useful evidence when analysing web traffic.

<br>



<div align="center">

⬅️ [Day 06 · hLLM Alone](./Day-06-hLLM-Alone.md)

<sub>Educational write-up based on an authorized TryHackMe room.</sub>

</div>
