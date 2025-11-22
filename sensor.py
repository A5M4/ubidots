import os, time, random
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("UBIDOTS_TOKEN")
DEVICE_LABEL = os.getenv("DEVICE_LABEL", "my_virtual_device")
BASE = os.getenv("UBIDOTS_BASE", "https://industrial.api.ubidots.com/api/v1.6")
HEADERS = {"X-Auth-Token": TOKEN, "Content-Type": "application/json"}
COMMAND_VARIABLE_ID = os.getenv("COMMAND_VAR_ID") 

def send_value(variable_label, value):
    url = f"{BASE}/devices/{DEVICE_LABEL}"
    payload = { variable_label: value }
    resp = requests.post(url, json=payload, headers=HEADERS)
    if resp.status_code in (200, 201):
        print(f"Sent {variable_label} = {value}")
    else:
        print("ERROR", resp.status_code, resp.text)

def read_command():
    url = f"{BASE}/variables/{COMMAND_VARIABLE_ID}/values?page_size=1"
    resp = requests.get(url, headers=HEADERS)
    if resp.ok:
        data = resp.json()
        if data["results"]:
            return data["results"][0]["value"]
    return None

if __name__ == "__main__":
    last_cmd = None
    FREEZE = False  
    try:
        while True:
            cmd = read_command()
            if cmd is not None and cmd != last_cmd:
                print("\nNew command received:", cmd)
                if cmd == 0:
                    FREEZE = True
                    print("Sensors are now FROZEN (no data will be sent).")
                elif cmd == 1:
                    FREEZE = False
                    print("Sensors RESUMED (data sending active).")
                last_cmd = cmd
            if FREEZE:
                print("Data frozen - skipping sensor upload.")
                time.sleep(5)
                continue  
            temp = round(20 + random.uniform(-2, 3), 2)
            hum = round(50 + random.uniform(-5, 5), 1)
            send_value("temperature", temp)
            send_value("humidity", hum)
            time.sleep(5)
    except KeyboardInterrupt:
        print("Stopped.")
