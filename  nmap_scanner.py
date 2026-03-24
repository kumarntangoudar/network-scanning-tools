import subprocess

def check_nmap():
    try:
        subprocess.run(['nmap', '--version'], stdout=subprocess.PIPE)
        return True
    except:
        return False


def save_to_file(output):
    with open("nmap_results.txt", "w") as f:
        f.write(output)
    print("Results saved to nmap_results.txt")


def run_scan(target, choice):
    if choice == "1":
        cmd = ['nmap', '-sn', target]     # Host discovery
    elif choice == "2":
        cmd = ['nmap', target]            # Port scan
    elif choice == "3":
        cmd = ['nmap', '-sV', target]     # Service detection
    elif choice == "4":
        cmd = ['nmap', '-O', target]      # OS detection
    else:
        print("Invalid choice")
        return

    try:
        print("\n⏳ Scanning... Please wait...\n")

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=40
        )

        print("Scan Completed!\n")
        print(result.stdout)

        save = input("\nSave results to file? (y/n): ")
        if save.lower() == 'y':
            save_to_file(result.stdout)

    except subprocess.TimeoutExpired:
        print("Scan timed out")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Nmap Scanner ===")

    if not check_nmap():
        print("Nmap is not installed")
        exit()

    target = input("Enter target IP or domain: ")

    print("\nSelect Scan Type:")
    print("1. Host Discovery (-sn)")
    print("2. Port Scan")
    print("3. Service Detection (-sV)")
    print("4. OS Detection (-O)")

    choice = input("Enter choice (1-4): ")

    run_scan(target, choice)