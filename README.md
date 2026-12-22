# Exploring Cybersecurity with Python

Hi! I'm Advait, and this repository is a collection of Python projects I've been working on while exploring cybersecurity and learning more about how different security concepts work.

I've always been interested in understanding how technology works behind the scenes, especially when it comes to digital security. Rather than just learning the theory, I wanted to experiment with Python and build small tools that demonstrate some of these concepts.

These projects are a mix of experiments, prototypes and practical coding exercises. They aren't intended to be professional security tools, but they've helped me understand the basics and improve my programming skills.

## 🔐 My Projects

### 1. Malware Hash Checker

This project explores how file hashing can be used to identify potentially malicious files.

The program uses the SHA-256 hashing algorithm to generate a unique hash based on a file's contents. It then compares that hash against a list of known example hashes.

The main concept behind this is that even a small change to a file can produce a different hash. This makes hashing useful when checking whether a file matches a known reference.

While building this, I explored file handling, Python's `hashlib` library and how hashing can be used in basic malware detection.

### 2. File Integrity Monitor

This project looks at how changes to files can be detected using cryptographic hashes.

It calculates file hashes and uses them as a reference to identify whether files have been modified. If the contents of a file change, its hash will also change, allowing the program to flag the modification.

I built this to understand the basics of file integrity monitoring and how similar ideas can be used to identify unexpected changes in a system.

### 3. Phishing Email Checker

For this project, I created a simple Python application that checks email content for words and phrases commonly associated with suspicious messages.

It uses keyword matching to identify potentially concerning language and provides an indication of whether an email might need further inspection.

This gave me an opportunity to experiment with text processing, conditional statements and building a basic interface using Tkinter.

It is worth noting that keyword matching alone cannot reliably determine whether an email is a phishing attempt.

### 4. Suspicious Process Checker

This project explores basic process monitoring using Python.

It uses the `psutil` library to retrieve information about running processes and checks process names against a list of keywords that I have defined.

The aim was to understand how Python can interact with information about running applications and how process monitoring can contribute to system security.

A process name by itself cannot establish whether something is malicious, so this is only a basic demonstration.

### 5. IoT Network Exposure Review

This project explores network security, particularly the idea of identifying open ports on devices.

Using Python and Nmap, the program checks network port information and assigns basic risk labels to the results.

I wanted to understand how exposed network services can create potential security concerns, especially in environments where multiple connected devices are involved.

This project also introduced me to network scanning concepts and how automated tools can help organise technical information.

Network scanning should only be performed on devices and networks where permission has been given.

### 6. Password Strength and Hashing Experiment

This project explores password strength and the basics of password hashing.

It includes a password strength checker that looks at characteristics such as length and character variety. I also experimented with a basic offline wordlist comparison to understand how password guesses can be compared against stored hashes.

This helped me learn more about hashing, password security and why weak passwords can be a security risk.

One important thing I learned is that SHA-256 on its own is not suitable for securely storing passwords. Modern password storage should use dedicated algorithms such as Argon2, bcrypt or scrypt.

## What I've Learned

Working on these projects has helped me become more comfortable with Python and understand how programming can be applied to cybersecurity.

I've explored libraries such as `hashlib` and `psutil`, experimented with Tkinter interfaces, worked with file operations and learned some of the fundamentals of network security.

I've also started to understand that building a security tool isn't just about making the code work. It's important to consider limitations, false positives, reliability and responsible use.

## What's Next?

I'm planning to keep improving these projects, explore more cybersecurity concepts and build more advanced applications as I develop my programming skills.

This repository will continue to grow as I learn and experiment with new ideas.

---

**Thanks for checking out my projects!**

*Learning by building, experimenting and improving.*
