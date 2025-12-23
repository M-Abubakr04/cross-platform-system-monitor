import platform
import os
import time
import shutil

# ---------------- WINDOWS INFO ----------------
def windows_info():
    print("************* Collecting Windows System Info *************")
    time.sleep(2)

    print(f"Operating System: {platform.system()}")
    print(f"Hostname: {os.popen('hostname').read().strip()}")
    print(f"Current User: {os.popen('echo %USERNAME%').read().strip()}")
    print(os.popen('systeminfo | find "System Boot Time"').read().strip())

    print("\nDisk Information:")
    print(os.popen("wmic logicaldisk get size,freespace,caption").read())

    # ---- C Drive ----
    print("---- C Drive ----")
    total, used, free = shutil.disk_usage("C:\\")
    usage = (used / total) * 100
    print(f"Usage: {usage:.2f}%")
    if usage >= 80:
        print("WARNING: Disk usage exceeded threshold")
    else:
        print("Disk usage is normal")

    # ---- D Drive ----
    print("---- D Drive ----")
    try:
        total, used, free = shutil.disk_usage("D:\\")
        usage = (used / total) * 100
        print(f"Usage: {usage:.2f}%")
        if usage >= 80:
            print("WARNING: Disk usage exceeded threshold")
        else:
            print("Disk usage is normal")
    except FileNotFoundError:
        print("D Drive not found.")

# ---------------- LINUX INFO ----------------
def linux_info():
    print("************* Collecting Linux System Info *************")
    time.sleep(2)

    print(f"Operating System: {platform.system()}")
    print(f"Hostname: {os.popen('hostname').read().strip()}")
    print(f"Current User: {os.popen('whoami').read().strip()}")
    print(f"Uptime: {os.popen('uptime | cut -c 1-18').read().strip()}")

    command = """df -h | awk '$1=="/dev/sda1" || $1=="/dev/sda5" {
        usage=$5; gsub("%","",usage)
        if (usage > 85)
            print "HIGH USAGE:", $1, $5
        else
            print "OK:", $1, $5
    }'"""
    print(os.popen(command).read())

# ---------------- WINDOWS LOG ANALYZER ----------------
def windows_log_analyzer():
    print("************* Collecting Windows Logs *************")

    errors = os.popen('wevtutil qe System /q:"*[System[(Level=2)]]" /f:text').read()
    error_count = len(errors.strip().split("\n\n"))
    print("Error Count: " + str(error_count))

    warnings = os.popen('wevtutil qe System /q:"*[System[(Level=3)]]" /f:text').read()
    warning_count = len(warnings.strip().split("\n\n"))
    print("Warning Count: " + str(warning_count))

    success = os.popen('wevtutil qe Security /q:"*[System[(EventID=4624)]]" /f:text').read()
    success_count = len(success.strip().split("\n\n"))
    print("Successful Logins: " + str(success_count))

    failed = os.popen('wevtutil qe Security /q:"*[System[(EventID=4625)]]" /f:text').read()
    failed_count = len(failed.strip().split("\n\n"))
    print("Failed Logins: " + str(failed_count))

# ---------------- LINUX LOG ANALYZER ----------------
def linux_log_analyzer():
    print("************* Collecting Linux Logs *************")

    error_count = 0
    warning_count = 0

    with open("/var/log/syslog") as f:
        for line in f:
            if "error" in line.lower():
                error_count += 1
            if "warning" in line.lower():
                warning_count += 1

    print("Error Logs: " + str(error_count))
    print("Warning Logs: " + str(warning_count))

    success_login = 0
    failed_login = 0

    with open("/var/log/auth.log") as f:
        for line in f:
            if "accepted password" in line.lower():
                success_login += 1
            if "failed password" in line.lower():
                failed_login += 1

    print("Successful Logins: " + str(success_login))
    print("Failed Logins: " + str(failed_login))

# ---------------- MENU ----------------
def menu():
    print("\n========= SYSTEM MONITORING TOOL =========")
    print("1. System Information & Disk Monitoring")
    print("2. System Log Analysis")
    print("3. Exit")
    return input("Enter your choice: ")

# ---------------- RUN SCRIPT ----------------
choice = menu()
os_type = platform.system()

if choice == "1":
    if os_type == "Windows":
        windows_info()
    elif os_type == "Linux":
        linux_info()
    else:
        print("Unsupported OS")

elif choice == "2":
    if os_type == "Windows":
        windows_log_analyzer()
    elif os_type == "Linux":
        linux_log_analyzer()
    else:
        print("Unsupported OS")

elif choice == "3":
    print("Exiting... Goodbye!")

else:
    print("Invalid choice. Exiting...")

