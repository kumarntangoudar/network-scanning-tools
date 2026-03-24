Network Scanning Automation

Project Description

This project is built using Python to automate basic network scanning tasks. It includes three different tools: a ping scanner, an ARP scanner, and an Nmap scanner. These tools help to find active systems on a network, identify connected devices, and detect open ports.

Requirements

To run this project, you need Python 3 installed on your system. You also need to install Nmap.

How to Install Nmap

On Kali Linux, open the terminal and run the following commands:

sudo apt update
sudo apt install nmap

How to Run the Project

First open the terminal and go to the project folder.

To run the ping scanner, type:
python3 ping_scanner.py

To run the ARP scanner, type:
python3 arp_scanner.py

To run the Nmap scanner, type:
python3 nmap_scanner.py

Example Output

In the ping scanner, you will see whether a website or IP address is reachable along with the response time.

In the ARP scanner, you will see a list of IP addresses and their corresponding MAC addresses.

In the Nmap scanner, you will see open ports and the services running on them.

Screenshots

All screenshots of the project output are saved in the screenshots folder.

Ethics and Safety

This project is only for learning purposes. You should scan only the networks that you own or have permission to test. Scanning unauthorized systems is illegal.

Author

Kumar