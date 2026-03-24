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
        cmd = ['nmap', '-sn', target]
    elif choice == "2":
        cmd = ['nmap', target]
    elif choice == "3":
        cmd = ['nmap', '-sV', target]
    elif choice == "4":
        cmd = ['nmap', '-O', target]
    else:
        print("Invalid choice")
        return

    try:
        print("\nScanning...\n")

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=40
        )

        print(result.stdout)

        save = input("Save results? (y/n): ")
        if save.lower() == 'y':
            save_to_file(result.stdout)

    except subprocess.TimeoutExpired:
        print("Scan timed out")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Nmap Scanner ===")

    if not check_nmap():
        print("Nmap not installed")
        exit()

    target = input("Enter target IP or domain: ")

    print("\nSelect Scan Type:")
    print("1. Host Discovery (-sn)")
    print("2. Port Scan")
    print("3. Service Detection (-sV)")
    print("4. OS Detection (-O)")

    choice = input("Enter choice (1-4): ")

    run_scan(target, choice)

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
        cmd = ['nmap', '-sn', target]
    elif choice == "2":
        cmd = ['nmap', target]
    elif choice == "3":
        cmd = ['nmap', '-sV', target]
    elif choice == "4":
        cmd = ['nmap', '-O', target]
    else:
        print("Invalid choice")
        return

    try:
        print("\nScanning...\n")

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=40
        )

        print(result.stdout)

        save = input("Save results? (y/n): ")
        if save.lower() == 'y':
            save_to_file(result.stdout)

    except subprocess.TimeoutExpired:
        print("Scan timed out")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Nmap Scanner ===")

    if not check_nmap():
        print("Nmap not installed")
        exit()

    target = input("Enter target IP or domain: ")

    print("\nSelect Scan Type:")
    print("1. Host Discovery (-sn)")
    print("2. Port Scan")
    print("3. Service Detection (-sV)")
    print("4. OS Detection (-O)")

    choice = input("Enter choice (1-4): ")

    run_scan(target, choice)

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
        cmd = ['nmap', '-sn', target]
    elif choice == "2":
        cmd = ['nmap', target]
    elif choice == "3":
        cmd = ['nmap', '-sV', target]
    elif choice == "4":
        cmd = ['nmap', '-O', target]
    else:
        print("Invalid choice")
        return

    try:
        print("\nScanning...\n")


        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=40
        )

        print(result.stdout)

        save = input("Save results? (y/n): ")
        if save.lower() == 'y':
            save_to_file(result.stdout)

    except subprocess.TimeoutExpired:
        print("Scan timed out")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Nmap Scanner ===")

    if not check_nmap():
        print("Nmap not installed")
        exit()

    target = input("Enter target IP or domain: ")

    print("\nSelect Scan Type:")
    print("1. Host Discovery (-sn)")
    print("2. Port Scan")
    print("3. Service Detection (-sV)")
    print("4. OS Detection (-O)")

    choice = input("Enter choice (1-4): ")

    run_scan(target, choice)
