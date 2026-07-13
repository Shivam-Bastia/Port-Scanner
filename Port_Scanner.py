import socket
target = input("Enter target IP or domain: ")
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    8080: "HTTP-Alt"
}
print(f"\nScanning target: {target}\n")
for port in range(1, 1025):
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(0.5)
    result = scanner.connect_ex((target, port))
    if result == 0:
        service = common_ports.get(port, "Unknown Service")
        print(f"[OPEN] Port {port} --> {service}")
    scanner.close()
print("\nScan Complete")