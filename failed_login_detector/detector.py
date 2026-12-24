
from collections import defaultdict

THRESHOLD = 5
LOG_FILE = "auth.log"

failed_attempts = defaultdict(int)

with open(LOG_FILE, "r") as file:
    for line in file:
        if line.startswith("FAILED_LOGIN"):
            parts = line.split()

            ip_address = parts[1]
            failed_attempts[ip_address] += 1

print("\n=== SOC FAILED LOGIN REPORT ===")

for ip, attempts in failed_attempts.items():
    print(f"IP: {ip} | Failed attempts: {attempts}")

    if attempts >= THRESHOLD:
        print("ALERT: Suspicious login activity detected!")

