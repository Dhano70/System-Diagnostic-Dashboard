from fastapi import FastAPI

app = FastAPI()

SYSTEM_STATE = {"cpu_usage" : 0.0, 
                "ram_usage" : 0.0,
                "status" : "OFFLINE"}

@app.get("/")
def root():
    return SYSTEM_STATE

@app.post("/telemetry")
def update(cpu: float, ram: float):
    SYSTEM_STATE["cpu_usage"] = cpu
    SYSTEM_STATE["ram_usage"] = ram
    return {"result" : "succes"}