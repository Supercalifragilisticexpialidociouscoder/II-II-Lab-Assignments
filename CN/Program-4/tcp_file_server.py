"""
CN Lab - Program 4 : TCP client-server application for reliable file transfer
SERVER - acts as an office file-sharing server.
Commands from a client (one per line):
   LIST                         -> list files in the shared folder
   PUT <name> <size> <sha256>   -> followed by <size> bytes of file data
   GET <name>                   -> server sends "<size> <sha256>" then the data
TCP gives reliable, ordered delivery; SHA-256 checks that the file is intact.
"""
import hashlib
import os
import socket
import threading
from datetime import datetime

PORT = 5001
SHARED = "shared_files"
BUF = 4096


def log(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


def recv_line(conn):
    line = b""
    while not line.endswith(b"\n"):
        ch = conn.recv(1)
        if not ch:
            return None
        line += ch
    return line.decode().strip()


def recv_exact(conn, size):
    data = b""
    while len(data) < size:
        chunk = conn.recv(min(BUF, size - len(data)))
        if not chunk:
            break
        data += chunk
    return data


def client_thread(conn, addr):
    who = f"{addr[0]}:{addr[1]}"
    log(f"connection established with {who}")
    with conn:
        while True:
            line = recv_line(conn)
            if not line or line == "QUIT":
                break
            cmd, *args = line.split()
            if cmd == "LIST":
                files = sorted(os.listdir(SHARED))
                info = [f"{f} ({os.path.getsize(os.path.join(SHARED, f))} bytes)" for f in files]
                conn.sendall(("\n".join(info) or "(no files)").encode() + b"\n\n")
                log(f"{who} listed files")
            elif cmd == "PUT":
                name, size, digest = os.path.basename(args[0]), int(args[1]), args[2]
                data = recv_exact(conn, size)
                ok = hashlib.sha256(data).hexdigest() == digest and len(data) == size
                if ok:
                    with open(os.path.join(SHARED, name), "wb") as f:
                        f.write(data)
                conn.sendall(f"{'OK' if ok else 'ERROR'} {len(data)}\n".encode())
                log(f"received '{name}' from {who}: {len(data)} bytes, "
                    f"checksum {'verified' if ok else 'MISMATCH'}")
            elif cmd == "GET":
                path = os.path.join(SHARED, os.path.basename(args[0]))
                if not os.path.isfile(path):
                    conn.sendall(b"NOTFOUND\n")
                    log(f"{who} requested missing file '{args[0]}'")
                    continue
                data = open(path, "rb").read()
                conn.sendall(f"{len(data)} {hashlib.sha256(data).hexdigest()}\n".encode())
                conn.sendall(data)
                log(f"sent '{args[0]}' to {who}: {len(data)} bytes")
    log(f"connection closed with {who}")


def main():
    os.makedirs(SHARED, exist_ok=True)
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)        # TCP socket
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("0.0.0.0", PORT))
    srv.listen(5)
    log(f"TCP file server listening on port {PORT}, sharing ./{SHARED}/")
    try:
        while True:
            conn, addr = srv.accept()                              # 3-way handshake done
            threading.Thread(target=client_thread, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print()
        log("server stopped")
    finally:
        srv.close()


if __name__ == "__main__":
    main()
