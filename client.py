import requests
import psutil

cpu_percent = psutil.cpu_percent(interval=1)
ram_percent = (psutil.virtual_memory()).percent

telementry_payload = {"cpu" : int(cpu_percent),
                      "ram" : int(ram_percent)}

r = requests.post("http://127.0.0.1:8000/telemetry", json = telementry_payload)

print("Server Response:", r.json())