#!/usr/bin/env python3
# minimal_sniffer.py
from scapy.all import sniff

def packet_callback(packet):
    # This function is called for every captured packet
    print(packet.summary())

# Start sniffing
# prn=packet_callback tells Scapy to run our function for each packet
# store=False tells Scapy not to keep all packets in memory
print("Starting sniffer... Press Ctrl+C to stop.")
sniff(prn=packet_callback, store=False)
