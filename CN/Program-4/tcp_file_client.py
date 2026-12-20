"""
CN Lab - Program 4 : TCP file transfer CLIENT
Usage : python3 tcp_file_client.py [server_ip]
Commands: list | send <file> | get <file> | quit
"""
import hashlib
import os
import socket
import sys
import time

SERVER = (sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1", 5001)
BUF = 4096


def recv_line(s):
    line = b""
    while not line.endswith(b"\n"):
        ch = s.recv(1)
        if not ch:
            break
        line += ch
    return line.decode().strip()


def send_file(s, path):
    if not os.path.isfile(path):
        print("   file not found:", path)
        return
    data = open(path, "rb").read()
    digest = hashlib.sha256(data).hexdigest()
    start = time.perf_counter()
    s.sendall(f"PUT {os.path.basename(path)} {len(data)} {digest}\n".encode())
    for i in range(0, len(data), BUF):                 # send in 4 KB chunks
        s.sendall(data[i:i + BUF])
    reply = recv_line(s)
    ms = (time.perf_counter() - start) * 1000
    print(f"   uploaded {path}: {len(data)} bytes in {ms:.1f} ms -> server says {reply}")
    print(f"   sha256 {digest[:32]}...")


def get_file(s, name):
    s.sendall(f"GET {name}\n".encode())
    header = recv_line(s)
    if header == "NOTFOUND":
        print("   server: file not found")
        return
    size, digest = header.split()
    size = int(size)
    data = b""
    while len(data) < size:
        data += s.recv(min(BUF, size - len(data)))
    ok = hashlib.sha256(data).hexdigest() == digest
    out = "downloaded_" + name
    open(out, "wb").write(data)
    print(f"   saved {out}: {len(data)} bytes, checksum {'OK' if ok else 'FAILED'}")


def list_files(s):
    s.sendall(b"LIST\n")
    while (line := recv_line(s)):
        print("   " + line)


def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(SERVER)                                  # TCP connection set-up
    print(f"Connected to file server {SERVER[0]}:{SERVER[1]}")
    while True:
        try:
            cmd = input("ftp> ").strip().split(maxsplit=1)
        except EOFError:
            break
        if not cmd:
            continue
        if cmd[0] == "quit":
            break
        elif cmd[0] == "list":
            list_files(s)
        elif cmd[0] == "send" and len(cmd) == 2:
            send_file(s, cmd[1])
        elif cmd[0] == "get" and len(cmd) == 2:
            get_file(s, cmd[1])
        else:
            print("   commands: list | send <file> | get <file> | quit")
    s.sendall(b"QUIT\n")
    s.close()
    print("Connection closed.")


if __name__ == "__main__":
    main()
