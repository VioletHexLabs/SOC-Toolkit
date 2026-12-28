
import requests
import sys

print("\nGARDEN MONITORING SYSTEM")
print("------------------------")

if len(sys.argv) != 2:
    print("Usage: python battery_client.py VOLTAGE")
    sys.exit()

try:
    voltage = float(sys.argv[1])

    battery_url = f"http://127.0.0.1:5000/battery/{voltage}"
    pump_url = "http://127.0.0.1:5000/pump"

    battery_response = requests.get(battery_url, timeout=5)
    pump_response = requests.get(pump_url, timeout=5)

    battery_response.raise_for_status()
    pump_response.raise_for_status()

    battery = battery_response.json()
    pump = pump_response.json()

    print("\nGARDEN SYSTEM REPORT")
    print("--------------------")
    print("Battery voltage:", battery["voltage"])
    print("Battery status:", battery["status"])
    print("Pump:", pump["pump"])
    print("Pump status:", pump["status"])
    print("Pump running:", pump["running"])

except ValueError:
    print("Please provide a valid voltage number.")

except requests.exceptions.RequestException as error:
    print("Could not connect to the garden API.")
    print(error)

