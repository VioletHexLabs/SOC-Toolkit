LOG_FILE = "../failed_login_detector/auth.log"
threshold = 3


failed_attempts = {}

try:
    with open(LOG_FILE, "r") as file:
        for line in file:
            if line.startswith("FAILED_LOGIN"):
                parts = line.split()
                ip = parts[1]

                if ip not in failed_attempts:
                    failed_attempts[ip] = 0

                failed_attempts[ip] += 1
except FileNotFoundError:
    print("ERROR: Authentication log not found.")
    raise SystemExit
suspicious_count = 0
highest_attempts = 0
most_suspicious_ip = None
print("===== SOC SECURITY REPORT =====")

for ip, attempts in failed_attempts.items():

    if attempts >= threshold:
        print("Suspicious activity:", ip)
        suspicious_count += 1

    if attempts > highest_attempts:
        highest_attempts = attempts
        most_suspicious_ip = ip
print("Total suspicious IPs:", suspicious_count)
print("Most suspicious IP:", most_suspicious_ip)
print("Failed attempts:", highest_attempts)
