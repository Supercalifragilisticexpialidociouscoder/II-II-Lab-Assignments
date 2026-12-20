#!/bin/bash
# CN Lab - Program 1 : network configuration & diagnostic commands (Linux)
ip -br addr              # list interfaces and IP addresses
ifconfig eth0            # NIC details: IP, netmask, MAC, packet counters
ip route                 # routing table / default gateway
arp -n                   # IP -> MAC mapping of devices on the LAN
ping -c 3 127.0.0.1      # test own TCP/IP stack
ping -c 3 192.0.2.1      # test reachability of gateway (router)
traceroute -m 3 192.0.2.1  # path taken by packets
nslookup google.com      # test DNS resolution
ping -c 2 -W 2 8.8.8.8   # test Internet reachability
netstat -i               # interface statistics (errors / drops)
ss -tuln | head -6       # listening TCP/UDP ports
ethtool -i eth0 | head -5  # NIC driver information
lspci -s 00:08.0         # NIC hardware (Ethernet controller)

# Windows equivalents: ipconfig /all, ping, tracert, nslookup, arp -a,
#                      netstat -an, getmac /v
