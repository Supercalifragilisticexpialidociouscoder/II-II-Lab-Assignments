"""
CN Lab - Program 2 : DNS-based client-server application (SERVER)
Accepts domain-name queries over UDP and returns the IP address.
Lookup order: 1) local cache / zone records  2) system resolver
"""
import socket
from datetime import datetime

HOST, PORT = "0.0.0.0", 9053

# Local DNS records (like a zone file of a small organisation)
RECORDS = {
    "mrtc.ac.in":        "103.21.58.140",
    "lms.mrtc.ac.in":    "103.21.58.141",
    "mail.mrtc.ac.in":   "103.21.58.150",
    "localhost":         "127.0.0.1",
    "printer.office.lan": "192.168.1.20",
    "fileserver.office.lan": "192.168.1.10",
}
cache = {}


def resolve(name):
    name = name.strip().lower().rstrip(".")
    if name in RECORDS:
        return RECORDS[name], "AUTHORITATIVE"
    if name in cache:
        return cache[name], "CACHE"
    try:
        ip = socket.gethostbyname(name)          # forward to system resolver
        cache[name] = ip
        return ip, "RESOLVED"
    except socket.gaierror:
        return None, "NXDOMAIN"


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    print(f"DNS server running on UDP port {PORT}  ({len(RECORDS)} local records)")
    try:
        while True:
            data, addr = sock.recvfrom(512)        # DNS messages are <= 512 bytes
            name = data.decode()
            ip, status = resolve(name)
            reply = f"{name} -> {ip}  [{status}]" if ip else f"{name} -> NOT FOUND [{status}]"
            sock.sendto(reply.encode(), addr)
            t = datetime.now().strftime("%H:%M:%S")
            print(f"[{t}] query from {addr[0]}:{addr[1]}  {name:<24} {status}")
    except KeyboardInterrupt:
        print("\nDNS server stopped.")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
