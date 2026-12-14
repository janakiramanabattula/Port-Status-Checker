# Port Status Checker

## Project Description
A Python-based TCP Port Status Checker that identifies whether a port on a host is Open or Closed using the socket module.

## Features
- TCP port checking
- Single port checking
- Port range checking (maximum 100 ports)
- 1-second socket timeout
- Hostname resolution error handling
- Open and Closed status display

## Technologies Used
- Python 3
- Socket Module
- Visual Studio Code
- Windows 11

## How to Run
1. Install Python 3.
2. Download or clone this repository.
3. Open the folder in VS Code.
4. Open the terminal.
5. Execute:

bash
python port_status_checker.py

## Example Input
text:
Enter host: 127.0.0.1
Enter port or range: 8000

## Sample Output
text:
Port 8000: Open
Port checking completed.

## Practical Testing
Start a local server:
bash
python -m http.server 8000

Run the checker. Port 8000 should show Open.

Stop the server using Ctrl+C. Port 8000 should show Closed.

## Common TCP Ports

- 22 – SSH (Secure Shell)
- 80 – HTTP (Hypertext Transfer Protocol)
- 443 – HTTPS (Secure HTTP)

## Permission and Safety
This tool must only be used on systems you own or have explicit permission to test.
For practice, use 127.0.0.1 or scanme.nmap.org, following the Nmap project's published usage guidelines.
Never scan unauthorized systems.

## Learning Outcomes
- Understanding TCP connections
- Learning socket programming
- Identifying open and closed ports
- Understanding basic network security

  Author
Cybersecurity & Digital Forensics Student
