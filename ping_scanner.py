import subprocess
import platform

def ping_host(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'

    result = subprocess.run(
        ['ping', param, '2', host],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    if result.returncode == 0:
        print(f"[+] {host} is UP")
    else:
        print(f"[-] {host} is DOWN")


if __name__ == "__main__":
    hosts = input("Enter multiple IPs/domains (comma separated): ").split(',')

    for host in hosts:
        ping_host(host.strip())
