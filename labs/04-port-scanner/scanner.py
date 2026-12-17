#!/usr/bin/env python3
"""YOUR port scanner. Fill in the TODOs.

Usage: python scanner.py 127.0.0.1 9000 9999

Only scan machines you own or have written permission to test.
"""
import socket
import sys


def check_port(host: str, port: int, timeout: float = 0.3) -> bool:
    """Return True if a TCP connection to host:port succeeds."""
    # TODO: create a socket, set a timeout, and try to connect.
    #       Hint: socket.connect_ex() returns 0 when the port is open.
    raise NotImplementedError


def grab_banner(host: str, port: int, timeout: float = 1.0) -> str:
    """Connect and return whatever the service sends first (its 'banner')."""
    # TODO: connect, then recv() up to 1024 bytes and decode it.
    raise NotImplementedError


def main() -> None:
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 9000
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 9999

    print(f"Scanning {host} ports {start}-{end}...")
    # TODO: loop over the range, print open ports and their banners.
    # Bonus: it's slow one port at a time. Try concurrent.futures.ThreadPoolExecutor.


if __name__ == "__main__":
    main()
