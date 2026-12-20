"""
CN Lab - Program 3 : Connectionless client-server application using UDP
Simulates a real-time multiplayer game server.
 - No connection set-up: every datagram is handled on its own.
 - Clients send JOIN / MOVE / CHAT / LEAVE messages.
 - Server keeps the game state and broadcasts updates to all players.
 - Sequence numbers are used to detect lost / out-of-order packets.
"""
import socket
from datetime import datetime

PORT = 9999
GRID = 10                      # 10 x 10 game board
players = {}                   # addr -> {"name", "x", "y", "seq"}


def log(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}")


def state():
    return " | ".join(f"{p['name']}({p['x']},{p['y']})" for p in players.values())


def broadcast(sock, msg, skip=None):
    for addr in players:
        if addr != skip:
            sock.sendto(msg.encode(), addr)


def handle(sock, data, addr):
    parts = data.decode().split(" ", 2)
    cmd = parts[0].upper()

    if cmd == "JOIN":
        players[addr] = {"name": parts[1], "x": 0, "y": 0, "seq": 0}
        log(f"{parts[1]} joined from {addr[0]}:{addr[1]}  (players: {len(players)})")
        sock.sendto(f"WELCOME {parts[1]}! Players: {state()}".encode(), addr)
        broadcast(sock, f"* {parts[1]} joined the game", skip=addr)
        return
    if addr not in players:
        sock.sendto(b"ERROR send JOIN <name> first", addr)
        return

    p = players[addr]
    if cmd == "MOVE":                               # MOVE <seq> <dx,dy>
        seq = int(parts[1])
        if seq <= p["seq"]:                          # old / duplicate packet
            log(f"{p['name']}: dropped out-of-order packet seq={seq}")
            return
        if seq != p["seq"] + 1:
            log(f"{p['name']}: packet loss detected, missing seq {p['seq'] + 1}..{seq - 1}")
        p["seq"] = seq
        dx, dy = map(int, parts[2].split(","))
        p["x"] = max(0, min(GRID - 1, p["x"] + dx))
        p["y"] = max(0, min(GRID - 1, p["y"] + dy))
        log(f"{p['name']} seq={seq} moved to ({p['x']},{p['y']})")
        broadcast(sock, f"STATE after {p['name']}#{seq}: {state()}")
    elif cmd == "CHAT":
        log(f"chat from {p['name']}: {' '.join(parts[1:])}")
        broadcast(sock, f"[{p['name']}] {' '.join(parts[1:])}")
    elif cmd == "LEAVE":
        log(f"{p['name']} left the game")
        del players[addr]
        broadcast(sock, f"* {p['name']} left the game")


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)    # UDP socket
    sock.bind(("0.0.0.0", PORT))
    log(f"UDP game server listening on port {PORT} (connectionless)")
    try:
        while True:
            data, addr = sock.recvfrom(1024)
            handle(sock, data, addr)
    except KeyboardInterrupt:
        print()
        log("server shutting down")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
