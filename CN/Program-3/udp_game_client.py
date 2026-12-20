"""
CN Lab - Program 3 : UDP game client
Usage : python3 udp_game_client.py <player_name> [server_ip] [loss_percent]
Keys  : w/a/s/d = move   say <msg> = chat   q = quit
loss_percent simulates a bad network by deliberately not sending some packets.
"""
import random
import socket
import sys
import threading
import time

name = sys.argv[1] if len(sys.argv) > 1 else "player"
SERVER = (sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1", 9999)
LOSS = int(sys.argv[3]) if len(sys.argv) > 3 else 0
MOVES = {"w": (0, 1), "s": (0, -1), "a": (-1, 0), "d": (1, 0)}

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
running = True


def receiver():
    """Runs in background: prints every datagram that arrives from the server."""
    while running:
        try:
            data, _ = sock.recvfrom(1024)
            print(f"   << {data.decode()}")
        except OSError:
            break


def send(msg):
    if LOSS and random.randint(1, 100) <= LOSS:
        print(f"   (packet '{msg}' lost on the network)")
        return
    sock.sendto(msg.encode(), SERVER)


def main():
    global running
    seq = 0
    threading.Thread(target=receiver, daemon=True).start()
    send(f"JOIN {name}")
    time.sleep(0.2)
    while True:
        try:
            cmd = input().strip()
        except EOFError:
            break
        if cmd == "q":
            break
        if cmd in MOVES:
            seq += 1
            dx, dy = MOVES[cmd]
            send(f"MOVE {seq} {dx},{dy}")
            time.sleep(0.1)
        elif cmd.startswith("say "):
            send(f"CHAT {cmd[4:]}")
            time.sleep(0.1)
    send("LEAVE")
    running = False
    sock.close()
    print("Disconnected.")


if __name__ == "__main__":
    main()
