# Lab 05: Web Server Log Forensics

**Skills:** incident response, log analysis, spotting attacker behaviour
**Difficulty:** ⭐⭐ Beginner+ (blue team)

## Story
On 3 Nov 2026 a company's web server was breached. You have its `access.log`
(Apache "combined" format). Work out what happened.

## Questions
1. What is the attacker's IP address?
2. What tool did they use to look for hidden directories?
3. Which payload finally got them past the login page?
4. What file did they steal, and how big was it?

**Flag format:** `FLAG{<attacker_ip>:<stolen_filename>}`
(for example `FLAG{10.0.0.1:passwords.txt}`)
Submit: `python ../../check_flag.py 05 "FLAG{...}"`

## Hints
<details><summary>Hint 1</summary>One IP gets far more 404 errors than everyone else. Count the 404s for each IP.</details>
<details><summary>Hint 2</summary>Look at the User-Agent strings (the last quoted field on each line).</details>
<details><summary>Hint 3</summary>The stolen file is the response with a huge byte count.</details>

## Tools to try
- PowerShell: `Select-String -Path access.log -Pattern " 404 "`
- Git Bash: `awk '{print $1}' access.log | sort | uniq -c | sort -rn | head`
- Python: write `my-tools/log_analyzer.py` that flags suspicious IPs automatically.
  It's the start of your own mini SIEM.
