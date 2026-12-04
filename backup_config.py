import os
from datetime import datetime
from dotenv import load_dotenv
from netmiko import ConnectHandler

# Load credentials from .env
load_dotenv()

device = {
    "device_type": "cisco_ios",
    "host": os.getenv("DEVICE_HOST"),
    "port": int(os.getenv("DEVICE_PORT", 22)),
    "username": os.getenv("DEVICE_USERNAME"),
    "password": os.getenv("DEVICE_PASSWORD"),
}

# Ensure the backups directory exists
os.makedirs("backups", exist_ok=True)

print(f"Connecting to {device['host']}...")

with ConnectHandler(**device) as net_connect:
    # Extract hostname from prompt (e.g., "R1#" -> "R1")
    hostname = net_connect.find_prompt().strip("#>")
    print(f"Connected to {hostname}. Fetching running configuration...")

    # Pull the full live configuration
    running_config = net_connect.send_command("show running-config")

    # Build filename: backups/R1_YYYY-MM-DD.txt
    current_date = datetime.now().strftime("%Y-%m-%d")
    filename = os.path.join("backups", f"{hostname}_{current_date}.txt")

    # Write output to file
    with open(filename, "w", encoding="utf-8") as f:
        f.write(running_config)

    print(f"Backup saved successfully to: {filename}")