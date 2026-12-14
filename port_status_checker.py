
import socket

host = input("Enter host: ")

try:
    ports = input("Enter port or range (example 8000 or 20-25): ")

    if "-" in ports:
        start, end = map(int, ports.split("-"))
    else:
        start = end = int(ports)

    if start < 1 or end > 65535 or start > end or end - start + 1 > 100:
        print("Invalid port range!")
    else:
        for port in range(start, end + 1):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)

            try:
                result = s.connect_ex((host, port))

                if result == 0:
                    print(f"Port {port}: Open")
                else:
                    print(f"Port {port}: Closed")

            except socket.gaierror:
                print("Error: Host name could not be resolved.")
                break

            finally:
                s.close()

except ValueError:
    print("Please enter a valid port number or range.")
