from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse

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

