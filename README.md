# Python Projects: Cybersecurity and Programming

This repository contains revised versions of my Python learning projects. I built them to practise programming while exploring file hashing, file integrity, process information, email text analysis, password concepts, network services, image processing, QR codes and algorithms.

These are learning projects, not production security products. Their results need context and independent verification.

## Cybersecurity projects

**Malware Hash Checker** calculates a file's SHA-256 digest in chunks and compares it with a local list of reference hashes. The included list is empty because a made-up or unverified hash list would be misleading. A non-match does not mean a file is safe.

**File Integrity Monitor** saves a baseline SHA-256 hash in a JSON file and compares later runs against it. It can show that a file changed, but cannot tell why it changed or whether ransomware was involved.

**Phishing Email Checker** is a small Tkinter interface that looks for selected words in pasted email text. It is a keyword demonstration only; it cannot reliably classify an email as safe or malicious.

**Process Name Review** uses `psutil` to read process IDs and names and flags names containing a few selected terms. A name match is not proof of malware, and no match does not prove a computer is clean.

**IoT Port Review** uses Nmap to inspect a small set of common TCP ports on a network supplied by the user. Only run it on a network you own or have explicit permission to assess. An open port is not automatically a vulnerability.

**Password Strength Demo** gives basic feedback about a made-up test password and optionally compares its SHA-256 hash against a tiny built-in sample list. Do not enter a real or reused password. SHA-256 alone is not appropriate for password storage; real systems should use a dedicated password-hashing algorithm such as Argon2id, scrypt or bcrypt.

**Login Lockout Demo** demonstrates an in-memory failed-attempt counter. It uses example credentials and is not a real authentication system.

## Other programming projects

**Image Pixel Shuffle** rearranges image pixels using a repeatable seed so the operation can be reversed. This is obfuscation, not encryption.

**QR Code Generator** creates a QR image from text or a URL.

**Maze Pathfinding** uses breadth-first search (BFS) to find a shortest route through a fixed maze.

**Merge Sort** implements the divide-and-conquer sorting algorithm.

**Light Reflection Simulation** traces a ray through a grid containing diagonal mirrors and displays the path in Tkinter.

**Game Folder Builder** copies matching game folders, writes a JSON summary and optionally runs the Go compiler when Go source files are present.

## Setup

Use Python 3.10 or newer. From this folder, install the optional packages:

```bash
python -m pip install -r requirements.txt
```

For the IoT port review, install the Nmap application separately and make sure the `nmap` command is available on your PATH.

Run an individual project, for example:

```bash
python malware_hash_checker.py
python file_integrity_monitor.py ./example.txt
python phishing_email_checker.py
python maze_pathfinding.py
```

Tkinter is included with many Python installations. On some Linux distributions it needs to be installed separately.

## Notes

I am continuing to learn and improve these projects. I welcome constructive feedback, especially on code clarity, testing and documentation.
