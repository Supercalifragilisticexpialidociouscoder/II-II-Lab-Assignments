"""
CN Lab - Program 1
Identify standard network hardware components (NIC, switch, router, cables)
and use network configuration / diagnostic commands to troubleshoot
connectivity issues in a small office network.

Works on Linux and Windows (uses ip/ifconfig on Linux, ipconfig on Windows).
"""
import platform
import re
import socket
import subprocess

IS_WIN = platform.system() == "Windows"

# ---------------- Part A : network hardware inventory ----------------
HARDWARE = [
    # (component, OSI layer, purpose)
    ("NIC (Network Interface Card)", "Layer 2",
     "Connects a PC to the LAN; has a unique MAC address"),
    ("Switch", "Layer 2", "Connects devices inside the office LAN using MAC tables"),
    ("Router", "Layer 3", "Connects the office LAN to other networks / Internet"),
    ("Wireless Access Point", "Layer 2", "Gives Wi-Fi access to laptops and phones"),
    ("Modem / ONT", "Layer 1", "Converts ISP signal (DSL/fibre) to Ethernet"),
    ("Cat5e / Cat6 UTP cable", "Layer 1", "Copper Ethernet cable with RJ-45 connectors"),
    ("Optical fibre cable", "Layer 1", "High-speed, long-distance backbone links"),
]


def show_hardware():
    print("=" * 78)
    print(" PART A : STANDARD NETWORK HARDWARE IN A SMALL OFFICE")
    print("=" * 78)
    print(f"{'Component':<30}{'OSI Layer':<11}Purpose")
    print("-" * 78)
    for name, layer, use in HARDWARE:
        print(f"{name:<30}{layer:<11}{use}")


def run(cmd):
    """Run a shell command and return (success, output)."""
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=20)
        return r.returncode == 0, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        return False, "timed out"


# ---------------- Part B : this machine's NIC details ----------------
def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))      # no packet is actually sent
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def default_gateway():
    if IS_WIN:
        ok, out = run("ipconfig")
        m = re.findall(r"Default Gateway[ .]*: ([\d.]+)", out)
    else:
        ok, out = run("ip route show default")
        m = re.findall(r"default via ([\d.]+)", out)
    return m[0] if m else None


def nic_details():
    print("\n" + "=" * 78)
    print(" PART B : NETWORK INTERFACE CARD (NIC) DETAILS OF THIS MACHINE")
    print("=" * 78)
    if IS_WIN:
        ok, out = run("getmac /v /fo list")
        print(out)
    else:
        ok, out = run("ip -br link")
        print(f"{'Interface':<12}{'State':<10}MAC address")
        for line in out.splitlines():
            p = line.split()
            if len(p) >= 3 and p[0] != "lo":
                print(f"{p[0]:<12}{p[1]:<10}{p[2]}")
    print(f"Hostname        : {socket.gethostname()}")
    print(f"IPv4 address    : {local_ip()}")
    print(f"Default gateway : {default_gateway()}")


# ---------------- Part C : step-by-step troubleshooting ----------------
def ping(host):
    flag = "-n 2 -w 2000" if IS_WIN else "-c 2 -W 2"
    ok, out = run(f"ping {flag} {host}")
    return ok


def dns_lookup(name):
    try:
        return True, socket.gethostbyname(name)
    except socket.gaierror as e:
        return False, str(e)


def troubleshoot():
    print("\n" + "=" * 78)
    print(" PART C : CONNECTIVITY TROUBLESHOOTING (bottom-up approach)")
    print("=" * 78)
    gw = default_gateway()
    steps = [
        ("1. Loopback (TCP/IP stack)", "127.0.0.1", lambda: ping("127.0.0.1")),
        ("2. Own NIC address",         local_ip(),  lambda: ping(local_ip())),
        ("3. Default gateway (router)", str(gw),     lambda: bool(gw) and ping(gw)),
        ("4. DNS resolution",          "google.com",
         lambda: dns_lookup("google.com")[0]),
        ("5. Internet host",           "8.8.8.8",   lambda: ping("8.8.8.8")),
    ]
    results = []
    for label, target, test in steps:
        ok = test()
        results.append(ok)
        print(f"{label:<32}{target:<18}{'PASS' if ok else 'FAIL'}")

    print("\nDiagnosis:")
    if not results[0]:
        print(" -> TCP/IP stack problem. Reinstall/reset the network stack.")
    elif not results[1]:
        print(" -> NIC / driver problem. Check NIC driver ('ip link' / Device Manager).")
    elif not results[2]:
        print(" -> Cannot reach router. Check cable, switch port LEDs and IP settings.")
    elif not results[3] and not results[4]:
        print(" -> LAN is fine (NIC, cable, switch, router OK) but traffic beyond the")
        print("    router is blocked. Check router WAN link / ISP / firewall rules.")
    elif not results[3]:
        print(" -> Internet works but DNS fails. Fix DNS server settings.")
    else:
        print(" -> All checks passed. Network is working correctly.")


if __name__ == "__main__":
    show_hardware()
    nic_details()
    troubleshoot()
