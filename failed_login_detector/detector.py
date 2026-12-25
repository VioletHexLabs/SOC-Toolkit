from collections import defaultdict

THRESHOLD = 5
LOG_FILE = "auth.log"


def load_logs():
    failed_attempts = defaultdict(int)

    try:
        with open(LOG_FILE, "r") as file:
            for line in file:
                if line.startswith("FAILED_LOGIN"):
                    parts = line.split()

                    if len(parts) >= 2:
                        ip_address = parts[1]
                        failed_attempts[ip_address] += 1

    except FileNotFoundError:
        print("ERROR: Authentication log not found.")
        return failed_attempts

    return failed_attempts

def analyze_logs(failed_attempts):
    print("\n=== SOC FAILED LOGIN REPORT ===")

    for ip, attempts in failed_attempts.items():
        print(f"IP: {ip} | Failed attempts: {attempts}")

        if attempts >= THRESHOLD:
            print("ALERT: Suspicious login activity detected!")


def find_suspicious_ips(failed_attempts):
    suspicious = {}

    for ip, attempts in failed_attempts.items():
        if attempts >= THRESHOLD:
            suspicious[ip] = attempts

    return suspicious


def find_suspicious_ips(failed_attempts):
    suspicious = {}

    for ip, attempts in failed_attempts.items():
        if attempts >= THRESHOLD:
            suspicious[ip] = attempts

    return suspicious


def main():
    failed_attempts = load_logs()
    analyze_logs(failed_attempts)


if __name__ == "__main__":
    main()

