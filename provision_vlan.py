import os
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

# Configuration commands to push
vlan_commands = [
    "vlan 100",
    "name AUTOMATION_TEST",
]

print(f"Connecting to {device['host']}...")

with ConnectHandler(**device) as net_connect:
    print("Pushing VLAN configuration...")
    config_output = net_connect.send_config_set(vlan_commands)
    print(config_output)

    print("\nVerifying VLAN creation...")
    verify_output = net_connect.send_command("show vlan brief")
    print(verify_output)