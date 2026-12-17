# 🛡️ Cyber Playground

My hands-on cybersecurity lab. I learn by breaking things (safely) and then fixing them.

Each lab is a small, self-contained challenge that runs **only on my own machine**.
You capture a `FLAG{...}`, check it, write up how you did it, and then switch to the
defender's side and fix the problem.

## Labs

| # | Lab | Skills | Side | Difficulty | Status |
|---|-----|--------|------|------------|--------|
| 01 | [Encoding vs. Encryption](labs/01-crypto-basics) | Base64, hex, Caesar | 🔴 Red | ⭐ | ⬜ |
| 02 | [Password Cracking](labs/02-password-cracking) | Hashing, dictionary attacks | 🔴 Red | ⭐⭐ | ⬜ |
| 03 | [SQL Injection](labs/03-sql-injection) | SQLi, UNION, parameterised queries | 🔴🔵 Both | ⭐⭐⭐ | ⬜ |
| 04 | [Port Scanner](labs/04-port-scanner) | Sockets, recon, banner grabbing | 🔴 Red | ⭐⭐ | ⬜ |
| 05 | [Log Forensics](labs/05-log-forensics) | Incident response, log analysis | 🔵 Blue | ⭐⭐ | ⬜ |
| -- | [Docker targets](docker) | Juice Shop, DVWA | 🔴 Red | ⭐⭐⭐+ | ⬜ |

Change ⬜ to ✅ as you finish each one.

## Getting started

Requirements: **Python 3.10+**. No packages to install. Docker is optional and only needed for the `docker/` targets.

```bash
cd labs/01-crypto-basics
# read the README, solve the lab, then:
python ../../check_flag.py 01 "FLAG{...}"
```

The flag checker only stores hashes of the flags, so it can't spoil the answers.

## Workflow for each lab
1. **Read** the lab README. Try it without hints first.
2. **Hack** it. Use hints only when you're stuck for real.
3. **Check** the flag with `check_flag.py`.
4. **Write up** what you did in `notes/` (copy `notes/TEMPLATE.md`).
5. **Defend.** Fix the bug or build the detection.
6. **Automate.** Turn what you did into a tool in `my-tools/`.

## Folder layout
```
labs/        challenges (one folder each)
docker/      larger vulnerable apps (Juice Shop, DVWA)
notes/       my writeups
my-tools/    scripts I write along the way
check_flag.py
```

## ⚠️ Rules of engagement
- Everything here is **deliberately vulnerable** and listens on `127.0.0.1` only.
  Never deploy it or expose it to a network.
- Only attack systems I own or have **written permission** to test.
  Unauthorised hacking is illegal, even "just to look."
- The techniques here are for learning, CTFs and defending systems.

## Where to practise next
- [picoCTF](https://picoctf.org): free, beginner-friendly CTFs
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/): Linux and shell skills
- [TryHackMe](https://tryhackme.com): guided rooms
- [Hack The Box](https://www.hackthebox.com): harder machines
- [PortSwigger Web Security Academy](https://portswigger.net/web-security): the best free web-security course
