#!/usr/bin/env python3
"""Check a captured flag without spoiling the answer.

Only SHA-256 hashes of the flags are stored here, so reading this file
won't give the answers away.

Usage:
    python check_flag.py 01 "FLAG{...}"
    python check_flag.py --list
"""
import hashlib
import sys

FLAG_HASHES = {
    "01": ["6505336d0c121287be4941f496375f6e1eb7f0f328c4a0ba4dd5b503f7ee14c1"],
    "02": ["cafe050227d52d407dc0c8d3ea3118d892fe0d8c58a9aacae7332522dd6787e9"],
    "03": [
        "340a04d253bf9a9ead574c39b4cf8bf3fc78536151027d92e433acadad1a6ee0",
        "0dd1d9c15fe5eca3e21e771fb77547a2ab1e9067b75b027897401f92ae5c5c9f",
    ],
    "04": ["9cd1cf47fea28354a6edb2a8bc6f80ef5b6f3f058b32dbc1c3c8ff22afbc36eb"],
    "05": ["a0d83665258f70c92d8acf8b19230cbd1432d8a8ee17a7d4cad3aefc379b0bbe"],
}


def main() -> int:
    if len(sys.argv) == 2 and sys.argv[1] == "--list":
        for lab, hashes in FLAG_HASHES.items():
            print(f"lab {lab}: {len(hashes)} flag(s)")
        return 0
    if len(sys.argv) != 3:
        print(__doc__)
        return 2

    lab, flag = sys.argv[1].zfill(2), sys.argv[2].strip()
    if lab not in FLAG_HASHES:
        print(f"Unknown lab '{lab}'. Try --list.")
        return 2

    digest = hashlib.sha256(flag.encode()).hexdigest()
    hashes = FLAG_HASHES[lab]
    if digest in hashes:
        n = hashes.index(digest) + 1
        print(f"[+] Correct! Lab {lab} flag {n}/{len(hashes)} captured.")
        print("    Now write it up in notes/ so you remember how you did it.")
        return 0
    print("[-] Not quite. Check spelling, case and the FLAG{...} wrapper.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
