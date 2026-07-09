import requests
import psutil
import time

while True:
    cpu_percent = psutil.cpu_percent(interval=1)
    ram_percent = (psutil.virtual_memory()).percent

    telementry_payload = {"cpu" : int(cpu_percent),
                        "ram" : int(ram_percent)}

    try:
        r = requests.post("http://127.0.0.1:8000/telemetry", json = telementry_payload)
        print("Server Response:", r.json())
    except requests.ConnectionError:
        print("Error: Could not connect to the server. Is main.py running?")

    time.sleep(2)