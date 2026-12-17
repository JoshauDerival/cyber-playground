#!/usr/bin/env python3
"""YOUR dictionary-attack password cracker. Fill in the TODOs.

Usage: python crack.py hashes.txt wordlist.txt
"""
import hashlib
import sys


def hash_word(word: str, algorithm: str) -> str:
    """Hash a word with the named algorithm (md5, sha1, sha256) and return hex."""
    # TODO: look at hashlib.new(algorithm, ...) and .hexdigest()
    raise NotImplementedError


def load_hashes(path: str) -> list[tuple[str, str, str]]:
    """Return a list of (username, algorithm, hash). Skip lines starting with #."""
    # TODO
    raise NotImplementedError


def main() -> None:
    hashes_file, wordlist_file = sys.argv[1], sys.argv[2]
    targets = load_hashes(hashes_file)
    # TODO: for each word in the wordlist, hash it with each target's algorithm
    #       and print "username: password" when it matches.
    # Think about it: why is it faster to hash each word once per algorithm
    # and look it up in a dict, instead of comparing against every target?


if __name__ == "__main__":
    main()
