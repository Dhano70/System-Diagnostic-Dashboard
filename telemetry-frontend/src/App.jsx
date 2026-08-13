import {useState, useEffect} from 'react'

function fetchTelemetry(setData) {
  fetch("http://127.0.0.1:8000/")
  .then((res) => res.json())
  .then((json) => setData(json))
  .catch((err) => console.error("Error connecting to FastAPI:", err))
}

function App() {

  const [data, setData] = useState({ current_status: 'OFFLINE', history: [] })

  useEffect(() => {
    fetchTelemetry(setData) //initial load

    const intervalID = setInterval(() => {
      fetchTelemetry(setData)
    }, 2000)

    return () => clearInterval(intervalID)
  }, [])

  return (
    <div>
      <h1>Server Telemetry Dashboard</h1>
      <h2>Status: {data.current_status}</h2>

      <h3>Recent History</h3>
      <ul>
        {data.history.map((snapshot, index) => (
          <li key = {index}>
            CPU: {snapshot.cpu}% | RAM: {snapshot.ram}%
          </li>
        ))}
      </ul>
    </div>
  )
}

export default App
