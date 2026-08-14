import {useState, useEffect} from 'react'
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, ResponsiveContainer } from 'recharts'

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
    <div style={{ padding: '2rem', maxWidth: '800px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      <h1>Server Telemetry Dashboard</h1>
      <h2>
        Status: {data.current_status}
      </h2>

      <h3>Live Hardware Telemetry</h3>

      {/* Chart Container */}
      <div style={{ width: '100%', height: 300, backgroundColor: '#1e293b', padding: '1rem', borderRadius: '8px' }}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data.history}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis hide />
            <YAxis domain={[0, 100]} stroke="#94a3b8" unit="%" />
            <Tooltip contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', color: '#fff' }} />
            
            {/* CPU Line (blue) */}
            <Line type="monotone" dataKey="cpu" stroke="#06b6d4" strokeWidth={3} isAnimationActive={true} name="CPU %" />
            
            {/* RAM Line (Purple) */}
            <Line type="monotone" dataKey="ram" stroke="#a855f7" strokeWidth={3} isAnimationActive={true} name="RAM %" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}

export default App
