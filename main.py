from operator import ipow


with open("sample.log", "r") as file:
    logs = file.readlines()

print(logs)

with open("sample.log", "r") as file:

    logs = file.readlines()

for line in logs:
    print(line.strip())

success = 0

with open("sample.log", "r") as file:

    for line in file:

        if "LOGIN_SUCCESS" in line:
            success += 1

print(success)

failed = 0

with open("sample.log", "r") as file:

    for line in file:

        if "LOGIN_SUCCESS" in line:
            success += 1

        elif "LOGIN_FAILED" in line:
            failed += 1

ip_attempts = {}

with open("sample.log", "r") as file:
    for line in file:
        if "ip=" in line:
            ip = line.split("ip=")[1].split()[0]
            if ip in ip_attempts:
                ip_attempts[ip] += 1
            else:
                ip_attempts[ip] = 1

for ip, attempts in ip_attempts.items():

    if attempts >= 3:
        print("Brute Force Suspected")

report = f"""
===== CYBERSHIELD REPORT =====

Successful Logins: {success}

Failed Logins: {failed}

Suspicious IPs:
"""

for ip, attempts in ip_attempts.items():

    if attempts >= 3:
        report += f"- {ip} with {attempts} attempts\n"

print(report)

with open("reports/report.txt", "w") as file:
    file.write(report)

if failed >= 6:
    risk = "HIGH"
elif failed >= 3:
    risk = "MEDIUM"
else:
    risk = "LOW"

