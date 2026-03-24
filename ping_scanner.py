import subprocess
import platform
import re

def ping_host(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'

    result = subprocess.run(
        ['ping', param, '2', host],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    output = result.stdout

    if result.returncode == 0:
        print(f"[+] {host} is UP")

        match = re.search(r'Average = (\d+)ms', output)
        if not match:
            match = re.search(r'avg[/=]([\d\.]+)', output)

        if match:
            print(f"    Avg Time: {match.group(1)} ms")
    else:
        print(f"[-] {host} is DOWN")
    
    print(f"\033[92m[+] {host} is UP\033[0m")
    print(f"\033[91m[-] {host} is DOWN\033[0m")

if __name__ == "__main__":
    hosts = input("Enter multiple IPs/domains (comma separated): ").split(',')

    for host in hosts:
        ping_host(host.strip())
    