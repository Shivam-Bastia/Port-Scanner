# 🌐 Python TCP Port Scanner

A lightweight TCP port scanner built using Python sockets to identify open ports and detect common network services.

---

## 📌 Overview

This project scans TCP ports on a target host to determine which ports are open. It also identifies common services running on those ports and demonstrates fundamental concepts used in network reconnaissance.

---

## 🚀 Features

- TCP Connect Scan
- Common Service Detection
- Configurable Timeout
- Fast Scanning
- Socket Programming

---

## 🛠 Technologies Used

- Python 3
- Socket Programming

---

## ▶️ Running the Project

```bash
python port_scanner.py
```

Enter the target IP address or hostname when prompted.

Example:

```
Enter target IP or hostname: scanme.nmap.org
```

---

## 📊 Example Output

```
Scanning scanme.nmap.org

[OPEN] 22 - SSH
[OPEN] 80 - HTTP
[OPEN] 443 - HTTPS

Scan complete.
```

---

## 📚 Concepts Demonstrated

- TCP Socket Programming
- Network Reconnaissance
- Port Enumeration
- Service Detection
- Timeout Optimization

---

## ⚠️ Disclaimer

This project is intended solely for educational purposes and should only be used to scan systems for which you have explicit authorization.

---
