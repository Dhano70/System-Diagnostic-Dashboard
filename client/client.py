import requests
import psutil
import time

SERVER_URL = "http://localhost:8000/telemetry"

def get_metrics():
    return {
        "cpu": int(psutil.cpu_percent(interval=1)),
        "ram": int(psutil.virtual_memory().percent)
    }

def send_telemetry():
    payload = get_metrics()
    try:
        r = requests.post(SERVER_URL, json=payload)
        print("Server Response:", r.json(), flush=True)
    except requests.ConnectionError:
        print("Error: Could not connect to the server. Is main.py running?", flush=True)

if __name__ == "__main__":
    while True:
        send_telemetry()
        time.sleep(2)