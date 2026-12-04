import logging
import os
from datetime import datetime
import yaml
from dotenv import load_dotenv
from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)

# Log to both automation.log and the terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("automation.log"),
        logging.StreamHandler(),
    ],
)

# Load credentials from .env
load_dotenv()
username = os.getenv("DEVICE_USERNAME")
password = os.getenv("DEVICE_PASSWORD")

os.makedirs("backups", exist_ok=True)

# Load device inventory from YAML
with open("devices.yaml", "r", encoding="utf-8") as f:
    inventory = yaml.safe_load(f)

for entry in inventory.get("devices", []):
    name = entry["name"]
    device = {
        "device_type": entry["device_type"],
        "host": entry["host"],
        "port": entry.get("port", 22),
        "username": username,
        "password": password,
        "conn_timeout": 5,
    }

    logging.info(f"Connecting to {name} ({device['host']})...")

    try:
        with ConnectHandler(**device) as net_connect:
            hostname = net_connect.find_prompt().strip("#>")
            logging.info(f"Connected to {hostname}. Fetching running-config...")

            running_config = net_connect.send_command("show running-config")

            current_date = datetime.now().strftime("%Y-%m-%d")
            filename = os.path.join("backups", f"{hostname}_{current_date}.txt")

            with open(filename, "w", encoding="utf-8") as out_file:
                out_file.write(running_config)

            logging.info(f"Backup saved successfully to: {filename}")

    except NetmikoTimeoutException:
        logging.error(f"TIMEOUT: Could not reach {name} ({device['host']}). Skipping.")
    except NetmikoAuthenticationException:
        logging.error(f"AUTH FAILED: Invalid credentials for {name} ({device['host']}). Skipping.")
    except Exception as err:
        logging.error(f"UNEXPECTED ERROR on {name}: {err}")