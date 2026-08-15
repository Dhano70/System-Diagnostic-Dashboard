# System Diagnostic Dashboard

A real-time server telemetry monitoring dashboard built with FastAPI, Python, and React. 

This application tracks live hardware performance metrics (CPU and RAM usage) and displays them via an interactive web interface.

---

## Tech Stack

* **Backend:** FastAPI, Uvicorn, Pydantic, psutil
* **Telemetry Collector:** Python (requests)
* **Frontend:** React, Vite, Recharts, HTML5, CSS3

---

## Project Architecture

```text
System-Diagnostic-Dashboard/
│
├── main.py              # FastAPI backend API server
├── client.py            # Hardware telemetry collector script
├── requirements.txt     # Python backend dependencies
├── .gitignore           # Git ignore configurations
└── telemetry-frontend/  # React Vite frontend application
```

---

## Getting Started and Installation

To run this project locally, ensure you have Python and Node.js installed on your machine. You will need to open three separate terminal windows to run the backend, the collector, and the frontend simultaneously.

### 1. Start the Backend API (main.py)
Install the required Python dependencies and start the FastAPI server:

```  
pip install -r requirements.txt  
uvicorn main:app --reload  
```

The API will be running at http://127.0.0.1:8000

### 2. Start the Telemetry Collector (client.py)
In a second terminal, run the Python client script to begin pushing live CPU and RAM metrics to the backend API:

```
python client.py
```

### 3. Start the Frontend Dashboard (telemetry-frontend)
In a third terminal, navigate to the frontend directory, install the JavaScript dependencies, and launch the development server:

```
cd telemetry-frontend
npm install
npm run dev
```

Open your browser and navigate to the local development URL provided by Vite (usually http://localhost:5173) to view your live dashboard.

## Features

**Real-Time Data Polling:** The React frontend fetches live metrics every 2 seconds.  
**Hardware Monitoring:** Tracks live CPU and RAM percentages via system utilities.  
**Interactive Visualization:** Renders dynamic historical trend lines using Recharts.