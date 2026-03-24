import subprocess
import re

def arp_scan():
    result = subprocess.run(
        ['arp', '-a'],
        stdout=subprocess.PIPE,
        text=True
    )

    output = result.stdout

    pattern = r'\((.*?)\)\s+at\s+([0-9a-fA-F:]{17})'
    matches = re.findall(pattern, output)

    devices = [(ip, mac) for ip, mac in matches]
    return devices


def print_table(devices):
    print("\nIP Address              MAC Address")
    print("------------------------------------")

    for ip, mac in devices:
        print(f"\033[96m{ip:<22}\033[0m {mac}")

    print(f"\nTotal entries: {len(devices)}")
    print("\033[92m=== ARP Scanner ===\033[0m")

if __name__ == "__main__":
    print("=== ARP Scanner ===")
    devices = arp_scan()
    print_table(devices)