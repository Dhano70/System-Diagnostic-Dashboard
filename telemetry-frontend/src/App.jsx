import {useState} from 'react'

function App() {

  const [data, setData] = useState({ current_status: 'OFFLINE', history: [] })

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
