from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

class TelemetryManager:
    def __init__(self):
        self.max_history = 10
        self.current_status = "OFFLINE"
        self.history = []

    def add_snapshot(self, cpu: float, ram: float):
        status = "WARNING" if cpu > 80 else "ONLINE"
        self.current_status = status

        self.history.append({"cpu": cpu, "ram": ram, "status": status})
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def get_data(self):
        return {
            "current_status": self.current_status,
            "history": self.history
        }

app = FastAPI()
telemetry_manager = TelemetryManager()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TelemetryData(BaseModel):
    cpu: float
    ram: float

@app.get("/")
def root():
    return telemetry_manager.get_data()

@app.post("/telemetry")
def receive_telemetry(data: TelemetryData):
    if data.cpu > 80:
        status = "WARNING"
    else:
        status = "ONLINE"

    global current_status
    current_status = status

    snapshot = {"cpu" : data.cpu, "ram" : data.ram, "status" : status}
    system_history.append(snapshot)
    if len(system_history) > 10:
        system_history.pop(0)
    
    SYSTEM_STATE["cpu_usage"] = data.cpu
    SYSTEM_STATE["ram_usage"] = data.ram
    SYSTEM_STATE["status"] = status

    return {"result" : "succes"}

@app.get("/dashboard", response_class = HTMLResponse)
def visuals():
    return f"""
    <html>
        <head>
            <title>My Dashboard</title>
            <meta http-equiv="refresh" content="2">
        </head>
        <body style="background-color: black; color: green; font-family: sans-serif;">
            <h1>Server Telemetry</h1>
            <h2>CPU Usage: {SYSTEM_STATE["cpu_usage"]}%</h2>
            <h2>RAM Usage: {SYSTEM_STATE["ram_usage"]}%</h2>
        </body>
    </html>
    """

