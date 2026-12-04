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

print(f"Connecting to {device['host']}:{device['port']}...")

with ConnectHandler(**device) as net_connect:
    prompt = net_connect.find_prompt()
    print(f"Success! Connected to device with prompt: {prompt}")