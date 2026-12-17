# Lab 02: Cracking Weak Password Hashes

**Skills:** hashing, dictionary attacks, why salting matters
**Difficulty:** ⭐⭐ Beginner+

## Story
A database dump leaked `hashes.txt`. The passwords were hashed with no salt.
Crack them using `wordlist.txt`.

## Your task
1. Finish the TODOs in `crack.py`.
2. Run `python crack.py hashes.txt wordlist.txt`.
3. The flag is the **admin's password** wrapped like this: `FLAG{password}`
4. Submit: `python ../../check_flag.py 02 "FLAG{...}"`

## Hints
<details><summary>Hint 1</summary>A hash is one-way. You can't reverse it, but you can hash every guess and compare the results.</details>
<details><summary>Hint 2</summary><code>hashlib.new("sha256", word.encode()).hexdigest()</code></details>
<details><summary>Hint 3</summary>Remember to strip the newline from each line of the wordlist. <code>"sunshine\n"</code> hashes to a different value than <code>"sunshine"</code>.</details>

## Going further
- Try the same hashes in **hashcat** or **John the Ripper** and compare the speed.
- Download the famous `rockyou.txt` wordlist and see how many more you could crack.
- **Defender side:** rewrite the storage using `hashlib.scrypt` or `bcrypt` with a salt.
  Why does a salt make your cracker useless against precomputed (rainbow) tables?
- Your `Hash_Identifier` project would fit here: can it tell which algorithm each hash uses?
