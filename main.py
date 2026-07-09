from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

SYSTEM_STATE = {"cpu_usage" : 0.0, 
                "ram_usage" : 0.0,
                "status" : "OFFLINE"}

class TelemetryData(BaseModel):
    cpu: float
    ram: float

@app.get("/")
def root():
    return SYSTEM_STATE

@app.post("/telemetry")
def receive_telemetry(data: TelemetryData):
    SYSTEM_STATE["cpu_usage"] = data.cpu
    SYSTEM_STATE["ram_usage"] = data.ram
    return {"result" : "succes"}

