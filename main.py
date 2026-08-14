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
    telemetry_manager.add_snapshot(data.cpu, data.ram)
    return {"result" : "succes"}