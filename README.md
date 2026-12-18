# CompTIA Security+ SY0-801 (Version 8) – Lab Sample Files

Welcome to the official sample files repository for the **CompTIA Security+ SY0-801 (Version 8) Exam Guide**.

This repository contains the supporting files required to complete selected hands-on labs included in the exam guide. These resources provide realistic, controlled training scenarios to help learners develop practical cybersecurity skills, analyze security events, investigate potential threats, and understand essential security operations.

All files are designed exclusively for educational and laboratory use.

## Repository Contents

The repository includes sample logs, email files, scripts, simulated system artifacts, and other resources organized according to their corresponding lab exercises.

### Directory Structure

```text
.
├── ir-logs/
│   ├── auth.log
│   ├── windows-security.csv
│   └── vpn-signins.csv
│
├── lab-files/
│   ├── lab5-07/
│   │   ├── Corefile
│   │   ├── db.example.com
│   │   └── invoice-phish.eml
│   │
│   ├── lab5-08/
│   │   └── webhook_receiver.py
│   │
│   └── lab5-11/
│       └── totp.py
│
└── lab510/
    ├── sysupdate.py
    └── suspect-usb.img
```

## Lab Resource Guide

The following table identifies the sample files associated with each lab exercise.

| Lab | Directory / Files | Description |
|---|---|---|
| Lab 3-12 | `ir-logs/` | Authentication logs, Windows security events, and VPN sign-in records for security log analysis. |
| Lab 3-13 | No sample files required | Complete the exercise using the instructions provided in the exam guide. |
| Lab 5-07 | `lab-files/lab5-07/` | Core dump, DNS-related sample file, and phishing email for investigation activities. |
| Lab 5-08 | `lab-files/lab5-08/webhook_receiver.py` | Python-based webhook receiver for the corresponding security exercise. |
| Lab 5-10 | `lab510/` | Simulated system update process and a USB disk image for investigation activities. |
| Lab 5-11 | `lab-files/lab5-11/totp.py` | Python implementation of Time-Based One-Time Password (TOTP) functionality. |

## Installation and Setup

Follow these steps to prepare the sample files in your lab virtual machine.

### Step 1: Download the Repository

Download the repository as a ZIP archive from GitHub or clone it using Git:

```bash
git clone <repository-url>
```

Alternatively, download the ZIP archive directly from the repository.

### Step 2: Extract the Sample Files

Copy the downloaded archive into your lab virtual machine.

Open a terminal and extract the archive into your home directory:

```bash
unzip Security_Plus_V8_New_Lab_Files.zip -d ~
```

This command extracts the sample resources while preserving the directory structure required by the lab exercises.

### Step 3: Verify the Installation

Navigate to your home directory:

```bash
cd ~
```

Check that the directories have been created:

```bash
ls -la
```

You should see the following directories:

```text
ir-logs/
lab-files/
lab510/
```

Verify the contents of individual lab directories before starting the exercises.

## Using the Lab Resources

1. Open the corresponding lab exercise in the **CompTIA Security+ SY0-801 (Version 8) Exam Guide**.
2. Review the lab objectives and follow the instructions provided.
3. Locate the required sample files using the directory structure documented above.
4. Use the recommended tools and commands specified in the exercise.
5. Analyze the provided data and complete the practical activities.
6. Review your findings against the learning objectives of the exercise.

**Important:** Keep the original sample files unchanged. If an exercise requires modifying a file, create a working copy whenever possible.

## Security and Safety Notice

All resources included in this repository are fictional and were created specifically for cybersecurity training and educational purposes.

- **Fictitious identities:** All IP addresses, hostnames, usernames, cryptographic keys, and authentication tokens are synthetic.
- **Reserved public IP addresses:** Public IP addresses use documentation-only ranges, including `192.0.2.0/24`, `198.51.100.0/24`, and `203.0.113.0/24`.
- **Private network addresses:** Internal IP addresses use private address ranges defined by RFC 1918.
- **Simulated processes:** The `sysupdate.py` script is a harmless simulated process developed for laboratory exercises.
- **Controlled environment:** Perform the exercises within your designated lab virtual machine or another isolated training environment.

These files are not intended for use against production systems or real-world networks.

## Requirements

To work with the provided resources, your lab environment may require:

- A Linux-based lab virtual machine.
- Python 3 for the supplied Python scripts.
- Terminal access and basic Linux command-line knowledge.
- Appropriate tools for inspecting log files, email artifacts, and disk images, as specified in individual exercises.

Additional dependencies, where required, are documented in the relevant lab instructions.

## Learning Objectives

Through these practical exercises, learners can develop experience in:

- Analyzing authentication and security event logs.
- Investigating suspicious login activity.
- Examining phishing email artifacts.
- Understanding DNS-related investigation data.
- Working with Python-based security utilities.
- Investigating simulated system processes.
- Examining removable storage artifacts.
- Understanding time-based one-time password authentication.

## Disclaimer

This repository is provided as a supplementary learning resource for the **CompTIA Security+ SY0-801 (Version 8) Exam Guide**.

CompTIA and Security+ are trademarks of CompTIA, Inc. This repository and its associated learning materials are independent educational resources and are not affiliated with, endorsed by, or sponsored by CompTIA.

For the best learning experience, use these sample files alongside the corresponding lab exercises in the exam guide.

---

**Happy Learning and Good Luck with Your CompTIA Security+ SY0-801 Preparation!**
