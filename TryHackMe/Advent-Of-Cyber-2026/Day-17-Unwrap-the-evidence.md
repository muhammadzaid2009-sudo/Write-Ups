# Unwrap the Evidence | AoC 2026 | Day 17 | TryHackMe

<img width="1912" height="722" alt="image" src="https://github.com/user-attachments/assets/2b6a428d-5743-4b88-bb1f-1f737321efed" />

🔗 **Room:** https://tryhackme.com/room/digitalforensics-aoc2026-0hl4xr6ed8

| | |
| :--- | :--- |
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026, Day 17 |
| **Tools Used** | [`file`](https://linux.die.net/man/1/file), [`xxd`](https://linux.die.net/man/1/xxd), [`hexedit`](https://github.com/pixel/hexedit), [`exiftool`](https://exiftool.org/), [`strings`](https://linux.die.net/man/1/strings), [`binwalk`](https://github.com/ReFirmLabs/binwalk), [`unzip`](https://linux.die.net/man/1/unzip) |
| **Skills** | [Digital forensics](https://en.wikipedia.org/wiki/Digital_forensics), file repair via [magic bytes](https://en.wikipedia.org/wiki/List_of_file_signatures), [EXIF](https://en.wikipedia.org/wiki/Exif) metadata, hidden data extraction |

---

## 📑 Table of Contents

1. [Task 1 | Introduction](#task-1--introduction)
2. [Task 2 | Bringing the evidence back to life](#task-2--bringing-the-evidence-back-to-life)
3. [Task 3 | What the File Remembers](#task-3--what-the-file-remembers)
4. [Task 4 | The Bandit's Hidden Stash](#task-4--the-bandits-hidden-stash)
5. [References](#-references)

---

## Task 1 | Introduction

<img width="960" height="150" alt="image" src="https://github.com/user-attachments/assets/9351664f-37d4-470e-a6d4-72651f28b200" />

The lights are out across Wareville. The GET Bandits have cut the power, and McSkidy's SOC hall is running on a dying backup generator. In the dark, she manages to recover a single file the bandits left behind on a machine at the power grid, but it is damaged, and nothing will open it.

That file is the only lead. Hidden inside it is the intel McSkidy needs to strike back and switch the town's power back on. Your job, as her last line of defence, is to bring that file back to life and pull out every secret it is hiding.

This is **[digital forensics](https://en.wikipedia.org/wiki/Digital_forensics)**: the art of examining a file the way a detective examines a crime scene, looking for what was left behind, what was hidden, and what it can tell us about what happened.

### 🎯 Learning Objectives

- Understand how a computer really identifies a file, and why a file can appear "broken"
- Repair a corrupted file by hand and open it
- Read the hidden information a file remembers about itself
- Uncover and extract data secretly hidden inside a file

### 🖥️ Connecting to the Machine

Before moving forward, review the questions in the connection card shown below:

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/df0eb586-413c-44d3-bd83-72e173799754" />

---

## Task 2 | Bringing the evidence back to life

When attackers want to hide what a file contains, one of the simplest and most effective things they can do is deliberately **corrupt** it. A corrupted file refuses to open, and to a casual observer it looks like useless junk. A forensic investigator knows the data is usually still intact and that a corrupted file can often be repaired and read.

There are several ways to corrupt a file. An attacker might tamper with bytes deep inside it, or damage the **magic bytes** at the very start. This task focuses on the second and most common case. To understand it, we first need to understand how a computer decides what a file actually is.

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/50e214eb-9213-4419-95e4-b569bcec99b7" />

### 🪪 How a Computer Knows What a File Is

The name of a file, including its extension like `.jpg`, is really just a label, and anyone can rename it. Forensic tools look **inside** the file instead of trusting its name. What they read are the very first few bytes, a hidden signature called the **magic bytes** (also called a [file signature](https://en.wikipedia.org/wiki/List_of_file_signatures)). Every file type begins with its own unique signature, which lets an investigator identify a file no matter what its name says.

You do not need to be an expert in bytes or [hexadecimal](https://en.wikipedia.org/wiki/Hexadecimal). Hold on to one idea: **the start of a file is its ID card, and each file type has a different ID.** Common ones:

| File Type | Magic Bytes (Hex) | Readable Marker |
| :--- | :--- | :--- |
| [JPEG](https://en.wikipedia.org/wiki/JPEG) image | `FF D8 FF` | JFIF / Exif |
| [PNG](https://en.wikipedia.org/wiki/PNG) image | `89 50 4E 47` | PNG |
| [PDF](https://en.wikipedia.org/wiki/PDF) document | `25 50 44 46` | %PDF |
| [ZIP](https://en.wikipedia.org/wiki/ZIP_(file_format)) archive | `50 4B 03 04` | PK |

> 📚 **Reference:** the full catalogue of signatures is on Wikipedia's [List of file signatures](https://en.wikipedia.org/wiki/List_of_file_signatures).

The attacker's trick: if you damage those first few bytes, every program checks the signature, fails to recognise it, and refuses to open the file, even though all the real data inside is intact. The investigator's job is to work out what the file really is and **restore that signature**.

> [!IMPORTANT]
> **Two ways to identify the file** (the table above has two useful columns):
>
> 1. **Partial damage:** a few original magic bytes survive, so you match those surviving bytes directly against the *Magic Bytes* column.
> 2. **Full wipe:** no magic bytes are left. Identify the file from the *Readable Marker* (like `JFIF` or `%PDF`), find that file type in the table, and restore its full signature.
>
> Keep both approaches in mind. You will need them.

### 🧪 Walking Through an Example

Suppose we recover a file with no extension and it will not open. First, ask the system to identify it with the [`file`](https://linux.die.net/man/1/file) command. It inspects the **actual contents** of a file and reports its type, which is why it is one of the first commands a forensic investigator runs.

```bash
user@tryhackme:~$ file suspect_file
suspect_file: data
```

The system says `data`, its way of saying *"I have no idea what this is."* That confirms the file has been tampered with.

To see the damage, look at the raw bytes using [`xxd`](https://linux.die.net/man/1/xxd). It displays a file as raw hexadecimal on the left and any readable text on the right. We only need the first couple of lines:

```bash
user@tryhackme:~$ xxd suspect_file | head -2
00000000: 0050 4446 2d31 2e37 0a25 c3a4 c3bc c3b6  .PDF-1.7.%......
00000010: c39f 0a32 2030 206f 626a 0a3c 3c2f 4c65  ...2 0 obj.<</Le
```

Here only the first byte was wiped to `00`. The rest survived: `50 44 46` is still there, and the readable text on the right clearly shows `PDF`. Checking the table, `%PDF` belongs to a PDF document with signature `25 50 44 46`, so the missing first byte must be `25`.

> [!NOTE]
> We were lucky here because most of the signature survived. In the real evidence you may not be so lucky, so remember the two approaches above.

Now repair it with [`hexedit`](https://github.com/pixel/hexedit), a [hex editor](https://en.wikipedia.org/wiki/Hex_editor) that lets you view and directly change individual bytes of a file. Forensic investigators and malware analysts use hex editors to examine and repair files at the byte level.

```bash
user@tryhackme:~$ hexedit suspect_file
```

**Tips for using `hexedit`:**

| Action | Keys |
| :--- | :--- |
| Move to the byte to change | Arrow keys (cursor starts on the first byte) |
| Overwrite a byte | Type the new hex value, e.g. `25` |
| Save and exit | `Ctrl` + `X`, then `Y` |
| Exit without saving | `Ctrl` + `C` |

After restoring the missing byte, run `file` again to confirm the repair:

```bash
user@tryhackme:~$ file suspect_file
suspect_file: PDF document, version 1.7
```

The file is recognised again and will now open normally. That is the whole technique: find whatever the file leaves behind (surviving magic bytes, or the readable marker), identify the true type from the table, and restore the correct signature.

### 🕵️ Now Help McSkidy

McSkidy stares at the file she pulled from the bandits' machine, sitting on the Desktop with no extension and named `grid_dump`. She double-clicks it. Nothing. It refuses to open, exactly like the corrupted file in our example.

**Getting started:** open the terminal from the Desktop (or from the applications menu). It opens in your home folder by default, so move into the Desktop folder first:

```bash
user@tryhackme:~$ cd Desktop
user@tryhackme:~/Desktop$ ls
grid_dump
```

Now apply what you just learned: use `file` to see how the system identifies it, then `xxd` to inspect the first bytes.

> [!IMPORTANT]
> Unlike the example, the **whole signature** at the start of this file has been wiped, so there are no surviving magic bytes to match. Look at the **readable marker** on the right-hand side, match that file type against the table, and restore its full signature in `hexedit`. Once repaired, open the image and study it closely. The bandits were working in a hurry and something in the image itself may give them away.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | When you first run the `file` command on the evidence (before repairing it), what does the system report the file type as? | `data` |
| 2 | What type of file is the evidence? | `JPEG` |
| 3 | What is the full magic byte signature (in hex) you restored to revive the evidence file? | `FF D8 FF` |
| 4 | What did the bandits name this operation? | `operation-blackout` |

**📸 Screenshots for each question:**

#### Q1. When you first run the `file` command on the evidence (before repairing it), what does the system report the file type as?

<img width="1091" height="488" alt="image" src="https://github.com/user-attachments/assets/ab6b02be-776d-4a83-906b-895adb51ed0b" />

**Answer:** `data`

#### Q2. What type of file is the evidence?

<img width="1438" height="558" alt="image" src="https://github.com/user-attachments/assets/d95bcbf8-3779-4df2-91c0-0db74b76af7e" />

**Answer:** `JPEG`

#### Q3. What is the full magic byte signature (in hex) you restored to revive the evidence file?

<img width="1564" height="775" alt="image" src="https://github.com/user-attachments/assets/41f77ccf-9c6c-4435-9075-1fc2e6cac208" />

**Answer:** `FF D8 FF`

#### Q4. What did the bandits name this operation?

**Answer:** `operation-blackout`

---

## Task 3 | What the File Remembers

Repairing a file is only the beginning. A file quietly records a great deal about itself, and a forensic investigator knows to look for it. For a photograph, this can include the exact moment it was taken, the device that took it, and sometimes even the location where it was captured. Attackers and careless users often forget this information is riding along inside their files, and it has cracked many real investigations.

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/af8216fa-4029-4b3c-b14c-63828f03a600" />

This hidden information is called **[metadata](https://en.wikipedia.org/wiki/Metadata)**, which simply means *data about data*. For photos it is stored in a standard called **[EXIF](https://en.wikipedia.org/wiki/Exif)** (Exchangeable Image File Format), which cameras and phones automatically write into every picture.

> 📚 **Further reading:** TryHackMe's [Intro to Digital Forensics](https://tryhackme.com/room/introdigitalforensics) room also covers reading photo metadata.

### 🧪 Walking Through an Example

To read metadata we use [`exiftool`](https://exiftool.org/). It reads and displays the hidden metadata inside a file, and it is a standard tool in real investigations, where photo metadata has been used to establish timelines and even place a suspect at a scene. Running it with no options shows everything it can find, often a long list:

```bash
user@tryhackme:~$ exiftool seized_photo.jpg
ExifTool Version Number         : 12.76
File Name                       : seized_photo.jpg
File Size                       : 60 kB
File Type                       : JPEG
MIME Type                       : image/jpeg
[... many fields ...]
Date/Time Original              : 2021:08:04 14:12:09
[... many fields ...]
GPS Position                    : 40 deg 41' 21.12" N, 74 deg 2' 40.20" W
Image Size                      : 800x600
```

A handy habit is to ask `exiftool` only for the fields you care about. Here we ask for the original date/time and GPS position with `-DateTimeOriginal` and `-GPSPosition`:

```bash
user@tryhackme:~$ exiftool -DateTimeOriginal -GPSPosition seized_photo.jpg
Date/Time Original              : 2021:08:04 14:12:09
GPS Position                    : 40 deg 41' 21.12" N, 74 deg 2' 40.20" W
```

`Date/Time Original` is the precise moment the photo was captured, and `GPS Position` is its location. The position is shown in degrees, minutes, and seconds (the "deg" format), which most online map services will not accept if pasted directly. To get [decimal coordinates](https://en.wikipedia.org/wiki/Decimal_degrees) ready for a map, use the `-c` option with `"%.6f"`:

```bash
user@tryhackme:~$ exiftool -c "%.6f" -GPSPosition seized_photo.jpg
GPS Position                    : 40.689200 N, 74.044500 W
```

> [!TIP]
> A map expects **latitude, longitude**, and any coordinate marked **West** or **South** needs a **minus sign**. So `40.689200 N, 74.044500 W` becomes `40.689200, -74.044500`. Paste that into an [online map service](https://www.google.com/maps) and it drops a pin on the location, in this case New York City.

### 🕵️ Now Help McSkidy

The file McSkidy repaired opened and gave up its first clue, but she is certain it holds more. She wants to know **when** the bandits were active and **where** they were operating from.

1. Read the original date and time to learn when the bandits struck.
2. Get the location in map-ready form using `-c "%.6f"`, writing it as `latitude, longitude` with a minus sign for any West or South value.
3. Paste the result into [Google Maps](https://www.google.com/maps) to find the city.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What is the original date and time the `grid_dump` photo was taken? (Format: YYYY:MM:DD HH:MM:SS) | `2026:12:15 03:47:22` |
| 2 | Paste the GPS coordinates into a mapping service. Which city do they point to? | `London` |

**📸 Screenshots for each question:**

#### Q1. What is the original date and time the `grid_dump` photo was taken? (Format: YYYY:MM:DD HH:MM:SS)

<img width="1367" height="529" alt="image" src="https://github.com/user-attachments/assets/3804fb1c-291c-44e5-b817-710bb73832e4" />

**Answer:** `2026:12:15 03:47:22`

#### Q2. Paste the GPS coordinates into a mapping service. Which city do they point to?

<img width="1162" height="244" alt="image" src="https://github.com/user-attachments/assets/89357f5c-752d-4f47-8d93-fe35b856022d" />

<img width="1920" height="995" alt="image" src="https://github.com/user-attachments/assets/74ea854b-e4d6-48d3-a5b5-5dce0838495a" />

**Answer:** `London`

---

## Task 4 | The Bandit's Hidden Stash

Skilled attackers rarely leave important information in the open. They hide it. Every file is really just a long stream of bytes, so readable notes, or even an entire second file, can be tucked away inside something as innocent as a photo. This idea is known as [steganography](https://en.wikipedia.org/wiki/Steganography) (hiding data inside other data). A casual glance would never find it, but a curious investigator knows the tools that reveal what is hidden.

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/12420dba-9020-4fc8-99a5-27398e06327e" />

### 🔤 Finding Hidden Text

The first tool is [`strings`](https://linux.die.net/man/1/strings). It scans a file's raw bytes and prints out anything that forms readable text, ignoring the rest. It is one of the first tools an analyst reaches for on a suspicious file, because hidden messages, file names, and other clues often sit in plain sight among the raw data.

```bash
user@tryhackme:~$ strings captured_image.jpg
JFIF
Exif
[... many lines of file data that are not useful to us ...]
secret_note.txt
secret_note.txt
REDACTED SECRET NOTE
```

Most of the output is just raw image data. Two things stand out:

1. A readable **note** left behind in the file.
2. A **file name**, `secret_note.txt`, sitting inside the image. A normal photo does not contain another file's name, so this strongly suggests a whole file is hidden inside.

> [!NOTE]
> The name may appear more than once, sometimes with odd characters attached. That is just the internal record-keeping of the hidden file, and the repetition is another hint that something is tucked inside.

### 🧩 Finding a File Hidden Inside Another File

To confirm whether a file really is hidden inside, use [`binwalk`](https://github.com/ReFirmLabs/binwalk). It searches a file for the signatures of other files buried inside it, and investigators and malware analysts use it constantly to pull concealed data out of innocent-looking files.

```bash
user@tryhackme:~$ binwalk captured_image.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01
12            0xC             TIFF image data, little-endian
54321         0xD431          Zip archive data, name: secret_note.txt
```

Reading the output:

| Line | Meaning |
| :--- | :--- |
| `JPEG image data` | The file begins as a normal JPEG. |
| `TIFF image data` | Part of the photo's own metadata ([TIFF](https://en.wikipedia.org/wiki/TIFF) structure). Nothing hidden here. |
| `Zip archive data, name: secret_note.txt` | **The smoking gun.** A Zip archive is buried inside the image. |

> [!IMPORTANT]
> The file *inside* the zip is called `secret_note.txt`, but the hidden thing concealed in the image is a **Zip archive**. Always trust what `binwalk` reports in the description column.

When a hidden archive is not protected, extract it directly with [`unzip`](https://linux.die.net/man/1/unzip):

```bash
user@tryhackme:~$ unzip captured_image.jpg
Archive:  captured_image.jpg
warning [captured_image.jpg]:  54321 extra bytes at beginning or within zipfile
  (attempting to process anyway)
 extracting: secret_note.txt
```

The hidden file is extracted and can now be read. The "extra bytes at beginning" warning is completely normal: it is simply `unzip` noticing the image data sitting in front of the hidden archive.

### 🔒 When the Archive is Password-Protected

Attackers often lock a hidden archive with a password. When that happens, `binwalk` describes the archive as **encrypted**, and `unzip` refuses to open it until you supply the password with the `-P` option:

```bash
unzip -P thepassword file.jpg
```

A locked archive is a strong hint that the password is hidden somewhere nearby, so the investigator's next job is to find it.

### 🕵️ Now Help McSkidy

McSkidy thinks like the adversary. She suspects the bandits hid far more than a stray line of text inside the evidence. Apply these tools to the real evidence: read the file's text carefully, confirm what is hidden inside, and notice whether it gives up its contents as easily as the example did. It may demand a key you have already come across.

### ✅ Questions and Answers

| # | Question | Answer |
| :-: | :--- | :--- |
| 1 | What password did you find hidden inside the file? | `bl4ck0ut` |
| 2 | According to the `binwalk` output, what type of file is hidden inside the image? | `Zip` |
| 3 | According to the recovered note, what is the IP address of the GET Bandits' control server? | `10.10.13.37` |
| 4 | According to the note, what must be disabled to restore the power? | `grid lockout` |

**📸 Screenshots for each question:**

#### Q1. What password did you find hidden inside the file?

<img width="1087" height="368" alt="image" src="https://github.com/user-attachments/assets/4bee641a-0c4e-463d-acec-b4d0aab9cf8c" />

**Answer:** `bl4ck0ut`

#### Q2. According to the `binwalk` output, what type of file is hidden inside the image?

<img width="1916" height="429" alt="image" src="https://github.com/user-attachments/assets/9c2a7a90-f0d2-4b00-bc21-39ced4395345" />

**Answer:** `Zip`

#### Q3. According to the recovered note, what is the IP address of the GET Bandits' control server?

<img width="1504" height="546" alt="image" src="https://github.com/user-attachments/assets/6fc5a02a-3d3d-41ab-8f19-586efc861214" />

**Answer:** `10.10.13.37`

#### Q4. According to the note, what must be disabled to restore the power?

**Answer:** `grid lockout`

### 🧾 All Answers at a Glance

| # | Task | Question | Answer |
| :-: | :--- | :--- | :--- |
| 1 | Task 2 | What does the `file` command report before repair? | `data` |
| 2 | Task 2 | What type of file is the evidence? | `JPEG` |
| 3 | Task 2 | What is the full magic byte signature you restored? | `FF D8 FF` |
| 4 | Task 2 | What did the bandits name this operation? | `operation-blackout` |
| 5 | Task 3 | What is the original date and time the `grid_dump` photo was taken? | `2026:12:15 03:47:22` |
| 6 | Task 3 | Which city do the GPS coordinates point to? | `London` |
| 7 | Task 4 | What password did you find hidden inside the file? | `bl4ck0ut` |
| 8 | Task 4 | What type of file is hidden inside the image (per `binwalk`)? | `Zip` |
| 9 | Task 4 | What is the IP address of the GET Bandits' control server? | `10.10.13.37` |
| 10 | Task 4 | What must be disabled to restore the power? | `grid lockout` |

---

## 🔖 Quick Reference

| Goal | Command |
| :--- | :--- |
| Identify a file by its contents | `file <filename>` |
| View raw bytes | `xxd <filename> \| head -2` |
| Edit bytes by hand | `hexedit <filename>` |
| Read all metadata | `exiftool <filename>` |
| Read date and GPS (map-ready) | `exiftool -c "%.6f" -DateTimeOriginal -GPSPosition <filename>` |
| Extract readable text | `strings <filename>` |
| Detect embedded files | `binwalk <filename>` |
| Extract a hidden zip | `unzip <filename>` |
| Extract a locked hidden zip | `unzip -P <password> <filename>` |

---

## 📚 References

### 🔧 Tools

| Tool | Link |
| :--- | :--- |
| `file` | [man page](https://linux.die.net/man/1/file) |
| `xxd` | [man page](https://linux.die.net/man/1/xxd) |
| `hexedit` | [GitHub: pixel/hexedit](https://github.com/pixel/hexedit) |
| `exiftool` | [Official site](https://exiftool.org/) |
| `strings` | [man page](https://linux.die.net/man/1/strings) |
| `binwalk` | [GitHub: ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk) |
| `unzip` | [man page](https://linux.die.net/man/1/unzip) |

### 🧠 Concepts

| Topic | Link |
| :--- | :--- |
| Digital forensics | [Wikipedia](https://en.wikipedia.org/wiki/Digital_forensics) |
| Magic bytes / file signatures | [List of file signatures](https://en.wikipedia.org/wiki/List_of_file_signatures) |
| Hexadecimal | [Wikipedia](https://en.wikipedia.org/wiki/Hexadecimal) |
| Hex editor | [Wikipedia](https://en.wikipedia.org/wiki/Hex_editor) |
| Metadata | [Wikipedia](https://en.wikipedia.org/wiki/Metadata) |
| EXIF | [Wikipedia](https://en.wikipedia.org/wiki/Exif) |
| Decimal degrees (GPS) | [Wikipedia](https://en.wikipedia.org/wiki/Decimal_degrees) |
| Steganography | [Wikipedia](https://en.wikipedia.org/wiki/Steganography) |
| Google Maps | [google.com/maps](https://www.google.com/maps) |

### 🚀 Keep Digging (TryHackMe)

Every tool used today, from `xxd` and `hexedit` to `strings` and `exiftool`, comes down to reading what a file is really made of. If you enjoyed this room, these are the next steps:

- [**Data Representation**](https://tryhackme.com/room/datarepresentation): how computers store data as binary and hexadecimal, the same hex you used to restore the magic bytes.
- [**Data Encoding**](https://tryhackme.com/room/dataencoding): how bytes become readable text, which is exactly what `xxd` and `strings` reveal inside a file.
- [**Intro to Digital Forensics**](https://tryhackme.com/room/introdigitalforensics): solve another case by reading document and photo metadata to track down where the evidence came from.
