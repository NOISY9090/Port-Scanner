import socket
from datetime import datetime

def scan_ports(target, start_port, end_port):
    print(f"Scanning target: {target}")
    print(f"Time started: {datetime.now()}")
    print("-" * 40)

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Could not resolve hostname.")
        return

    open_ports = []

    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # adjust timeout as needed
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "unknown"
            print(f"Port {port}: OPEN ({service})")
            open_ports.append(port)
        sock.close()

    print("-" * 40)
    print(f"Scan finished: {datetime.now()}")
    print(f"Open ports: {open_ports if open_ports else 'None found'}")

if __name__ == "__main__":
    target = input("Enter target IP or hostname: ").strip()
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))
    scan_ports(target, start_port, end_port)