# System Diagnostic Dashboard
![CI](https://github.com/Dhano70/System-Diagnostic-Dashboard/actions/workflows/ci.yml/badge.svg)

![System Diagnostic Dashboard Demo](./demo.gif)

A real-time server telemetry monitoring dashboard built with FastAPI, Python, and React. 

This application tracks live hardware performance metrics (CPU and RAM usage) and displays them via an interactive web interface.   
The status on the web app indicates the state(OFFLINE, ONLINE, WARNING) of the system.

---

## Tech Stack

* **Infrastructure & Containerization:** Docker, Docker Compose
* **Backend:** FastAPI, Uvicorn, Pydantic, psutil
* **Telemetry Collector:** Python (requests)
* **Frontend:** React, Vite, Recharts, HTML5, CSS3

---

## Project Architecture

```text
sd_dashboard/
├── backend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── main.py
│   └── requirements.txt
├── client/
│   ├── client.py
│   └── requirements.txt
├── frontend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
├── .gitignore
└── README.md
```

### Architecture Note on Host Telemetry:

The core server infrastructure (backend & frontend) is containerized via Docker for reliable deployment. To measure native bare-metal hardware accurately across macOS, Windows, and Linux without hypervisor/virtualization limits, the client.py collector runs directly on the host OS and streams telemetry to http://localhost:8000.

## Installation & Usage

### Prerequisites
* Option A (Recommended): Docker Desktop and Python 3 installed.
* Option B (Without Docker): Python 3 and Node.js installed.

### Option A: With Docker

#### 1. Start the Infrastructure:
```
docker compose up --build
```
* Frontend Dashboard: http://localhost:5173
* Backend API: http://localhost:8000

#### 2. Run the Host Telemetry Collector:
In a second terminal window, start the telemetry agent to collect native host metrics:

```
pip install -r client/requirements.txt
python client/client.py
```

### Option B: Without Docker (Manual Setup)

Run the backend, frontend, and client in three separate terminals:

#### 1. Backend:
```
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

#### 2. Frontend:
```
cd frontend && npm install && npm run dev
```

#### 3. Telemetry Collector:
```
pip install -r client/requirements.txt
python client/client.py
```

* Frontend Dashboard: http://localhost:5173  
* Backend API: http://localhost:8000

## Features

* **Real-Time Data Polling:** The React frontend fetches live metrics every 2 seconds.  
* **Hardware Monitoring:** Tracks live CPU and RAM percentages via system utilities.  
* **Interactive Visualization:** Renders dynamic historical trend lines using Recharts.   
* **Automated Threshold Alerting:** Automatically triggers an immediate visual warning  
on the web app whenever CPU usage exceeds the 80% threshold.
