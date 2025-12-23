# Cross-Platform System Monitoring Tool (Python)

 **menu-driven Python automation tool** that collects **system information, disk usage, and system log analysis** on both **Windows and Linux** operating systems.

This project is designed for **system administrators, DevOps learners, and cybersecurity students** who want hands-on experience with automation and monitoring.

---

# Features

# Cross-Platform Support
- Works on **Windows** and **Linux**
- Automatically detects the operating system using Python

---

# System Information & Disk Monitoring

# Windows
- Operating System
- Hostname
- Current User
- System Boot Time
- Disk information using `wmic`
- Disk usage monitoring:
  - **C Drive**      #Remember the disks are hard coded.
  - **D Drive**
- Warning if disk usage is **80% or higher**

# Linux
- Operating System
- Hostname
- Current User
- System uptime
- Disk usage monitoring:
  - `/dev/sda1`    #Remember the disks are are hard coded
  - `/dev/sda5`  
- Warning if disk usage exceeds **85%**

---

#Log Analysis

# Windows Logs
- System Errors (Level 2)
- System Warnings (Level 3)
- Successful login attempts (Event ID 4624)
- Failed login attempts (Event ID 4625)

# Linux Logs
- Error and warning count from:
  - `/var/log/syslog`
- Authentication logs from:
  - `/var/log/auth.log`
- Counts successful and failed login attempts

---

# Menu Interface
1.System Information & Disk Monitoring

2.System Log Analysis

3.Exit



---

## 🛠️ Technologies Used
- Python 3
- Built-in Python modules:
  - `os`
  - `platform`
  - `time`
  - `shutil`
- Native system commands:
  - **Windows:** `wmic`, `systeminfo`, `wevtutil`
  - **Linux:** `df`, `awk`, `uptime`

---

# How to Run

python system_monitor.py

# IMPORTANT NOTE:

This script should be run with Root privileges for better results

# Dependecies

Python Installed V3 recommended

# Tested on Windows 10 and Ubuntu 