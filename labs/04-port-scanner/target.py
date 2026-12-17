#!/usr/bin/env python3
"""Practice target: opens a few hidden services on 127.0.0.1 (your machine only).

Run this in one terminal, then point your scanner at 127.0.0.1 ports 9000-9999
from another terminal. Don't read the port list below until you've scanned!
"""
import socket
import threading

HOST = "127.0.0.1"

SERVICES = {
    9021: b"220 PlayFTP 1.0 ready\r\n",
    9180: b"HTTP/1.0 200 OK\r\nServer: tiny-httpd/0.3\r\n\r\nnothing here\r\n",
    9322: b"SSH-2.0-OpenSSH_7.2p2 Ubuntu-4ubuntu2.8\r\n",
    9666: b"secret-svc v2 | maintenance note: FLAG{b4nn3r_gr4bb1ng_ftw}\r\n",
    9808: b"+OK redis-ish 0.1\r\n",
}


def serve(port: int, banner: bytes) -> None:
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, port))
    srv.listen()
    while True:
        conn, _ = srv.accept()
        with conn:
            try:
                conn.sendall(banner)
            except OSError:
                pass


if __name__ == "__main__":
    for port, banner in SERVICES.items():
        threading.Thread(target=serve, args=(port, banner), daemon=True).start()
    print(f"Target is up on {HOST} with {len(SERVICES)} hidden services in 9000-9999.")
    print("Press Ctrl+C to stop.")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
