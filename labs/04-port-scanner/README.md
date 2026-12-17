# Lab 04: Build Your Own Port Scanner

**Skills:** TCP sockets, reconnaissance, banner grabbing, threading
**Difficulty:** ⭐⭐ Beginner+

## Setup
Terminal 1 (the target):
```
python target.py
```
Terminal 2 (you):
```
python scanner.py 127.0.0.1 9000 9999
```

## Your task
1. Finish the TODOs in `scanner.py`.
2. Find every open port between 9000 and 9999 and grab each banner.
3. One of the services gives away more than it should. That's your flag.
4. Submit: `python ../../check_flag.py 04 "FLAG{...}"`

Don't peek inside `target.py`. That would be like reading the answer key.

## Hints
<details><summary>Hint 1</summary><code>s = socket.socket(); s.settimeout(0.3); s.connect_ex((host, port)) == 0</code> means the port is open.</details>
<details><summary>Hint 2</summary>Many services greet you as soon as you connect. Just call <code>s.recv(1024)</code>.</details>
<details><summary>Hint 3</summary>Scanning 1000 ports one at a time is slow. A <code>ThreadPoolExecutor(max_workers=100)</code> makes it much faster.</details>

## Going further
- Run `nmap -sV -p 9000-9999 127.0.0.1` against the same target and compare the results with your scanner's.
- The banners show version numbers. Why does that help an attacker? (Search "OpenSSH 7.2p2 CVE".)
- ⚠️ Only scan your own machines or ones you have **written permission** to test.
  Scanning other people's networks can be illegal.
