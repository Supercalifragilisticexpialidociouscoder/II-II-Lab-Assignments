"""
CN Lab - Program 2 : DNS-based client-server application (CLIENT)
Sends domain names to the DNS server and prints the returned IP address.
Usage: python3 dns_client.py [server_ip]
"""
import socket
import sys
import time

SERVER = (sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1", 9053)


def query(sock, name):
    start = time.perf_counter()
    sock.sendto(name.encode(), SERVER)
    try:
        reply, _ = sock.recvfrom(512)
    except socket.timeout:
        return "Request timed out (server not reachable)", 0
    return reply.decode(), (time.perf_counter() - start) * 1000


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(3)
    print(f"Connected to DNS server {SERVER[0]}:{SERVER[1]}  (type 'exit' to quit)")
    while True:
        try:
            name = input("Enter domain name: ").strip()
        except EOFError:
            break
        if not name:
            continue
        if name.lower() == "exit":
            break
        answer, ms = query(sock, name)
        print(f"   {answer}   ({ms:.2f} ms)")
    sock.close()
    print("Client closed.")


if __name__ == "__main__":
    main()
