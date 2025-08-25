#!/usr/bin/env python3

import argparse
from scapy.all import sniff, wrpcap, rdpcap, sendp

def record_traffic(interface, output_file, count):
    """
    Capture network traffic from a given interface and save it to a file.
    """
    if count == 0:
        print(f"[*] Recording traffic on {interface}... Press Ctrl+C to stop.")
    else:
        print(f"[*] Recording {count} packets on {interface}...")

    try:
        packets = sniff(iface=interface, store=True, count=count)
        print(f"[*] Stopped recording. Saving {len(packets)} packets to {output_file}.")
        wrpcap(output_file, packets)
    except Exception as e:
        print(f"[!] An error occurred: {e}")

def replay_traffic(interface, input_file):
    """
    Replay network traffic from a file to a given interface.
    """
    print(f"[*] Replaying traffic from {input_file} to {interface}...")
    try:
        packets = rdpcap(input_file)
        sendp(packets, iface=interface)
        print(f"[*] Finished replaying {len(packets)} packets.")
    except Exception as e:
        print(f"[!] An error occurred: {e}")

def main():
    parser = argparse.ArgumentParser(description="A tool to record and replay network traffic.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Record command
    parser_record = subparsers.add_parser("record", help="Record network traffic.")
    parser_record.add_argument("-i", "--interface", required=True, help="The network interface to capture traffic from.")
    parser_record.add_argument("-o", "--output", required=True, help="The file to save the captured traffic to.")
    parser_record.add_argument("-c", "--count", type=int, default=0, help="The number of packets to capture (0 for infinite).")

    # Replay command
    parser_replay = subparsers.add_parser("replay", help="Replay network traffic.")
    parser_replay.add_argument("-i", "--interface", required=True, help="The network interface to send traffic to.")
    parser_replay.add_argument("--input", required=True, help="The file to read traffic from.")

    args = parser.parse_args()

    if args.command == "record":
        record_traffic(args.interface, args.output, args.count)
    elif args.command == "replay":
        replay_traffic(args.interface, args.input)

if __name__ == "__main__":
    main()
