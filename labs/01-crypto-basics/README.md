# Lab 01: Encoding vs. Encryption

**Skills:** Base64, hex, Caesar cipher, recognising encodings by sight
**Difficulty:** ⭐ Beginner

## Story
You found `secret.txt` on a compromised server. The admin was sure it was "encrypted."
It wasn't. It's wrapped in several layers of **encoding**. Peel them off to find the flag.

## Your task
1. Open `secret.txt`.
2. Work out what each layer is, decode it, and repeat.
3. Submit: `python ../../check_flag.py 01 "FLAG{...}"`

Try it by hand first (CyberChef: https://gchq.github.io/CyberChef/). Then write a
Python script in `my-tools/` that does every step for you.

## Hints (open one at a time)
<details><summary>Hint 1</summary>A string of letters, digits, <code>+</code> and <code>/</code> that ends in <code>=</code> is very often Base64.</details>
<details><summary>Hint 2</summary>If a string contains only <code>0-9</code> and <code>a-f</code>, it's probably hex. <code>bytes.fromhex()</code> is your friend.</details>
<details><summary>Hint 3</summary>The last layer looks like English with the letters shifted. There are only 25 possible shifts, so try them all.</details>

## Learn more
- Encoding (Base64, hex) is **reversible by anyone**. Encryption needs a **key**.
- Why does that matter? Look up "Base64 is not encryption" and real-world leaks it caused.
