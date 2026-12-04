# Python-Based Network Automation Engine

A Python automation toolkit using **Netmiko** to connect to Cisco IOS-XE network devices over SSH, back up live running configurations, and provision VLANs programmatically.

## Features
- **Connection Verification (`test_connection.py`):** Establishes an SSH session and verifies Privileged EXEC access.
- **Automated Config Backup (`backup_config.py`):** Extracts `show running-config` and saves timestamped `.txt` backups organized by device hostname.
- **VLAN Provisioning (`provision_vlan.py`):** Pushes configuration changes (`vlan 100`, `name AUTOMATION_TEST`) via `send_config_set()` and verifies state with `show vlan brief`.
- **Secure Credential Management:** Uses `.env` and `python-dotenv` to keep credentials out of source control.

## Prerequisites
- Python 3.10+
- Access to a Cisco IOS-XE device or [Cisco DevNet Always-On Sandbox](https://developer.cisco.com/sandbox)

## Setup & Usage
1. Clone the repository and create a virtual environment:
   ```bash
   git clone [https://github.com/loikk33/network-automation-engine.git](https://github.com/loikk33/network-automation-engine.git)
   cd network-automation-engine
   python -m venv venv