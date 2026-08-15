import {useState, useEffect} from 'react'
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, ResponsiveContainer } from 'recharts'

const API_BASE_URL = "http://127.0.0.1:8000"

async function fetchTelemetry(setTelemetry) {
  try {
    const response = await fetch(`${API_BASE_URL}/`)
    const telemetry = await response.json()
    setTelemetry(telemetry)
  } catch (err) {
    console.error("Error connecting to Telemetry API:", err)
  }
}

function App() {

  const [telemetry, setTelemetry] = useState({ current_status: 'OFFLINE', history: [] })

  useEffect(() => {
    fetchTelemetry(setTelemetry) //initial load

    const intervalID = setInterval(() => {
      fetchTelemetry(setTelemetry)
    }, 2000)

    return () => clearInterval(intervalID)
  }, [])

  return (
    <div style={{ padding: '2rem', maxWidth: '800px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      <h1>Server Telemetry Dashboard</h1>
      <h2>Status: {telemetry.current_status}</h2>
      <h3>Live Hardware Telemetry</h3>

      {/* Time Direction Label */}
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        paddingLeft: '60px',  
        paddingRight: '1rem', 
        color: '#64748b', 
        fontSize: '0.85rem', 
        marginBottom: '0.5rem', 
        fontWeight: 'bold' 
        }}>
          <span>← Older History</span>
          <span style={{ color: '#64748b' }}>Live Data →</span>
      </div>

      {/* Chart Container */}
      <div style={{ width: '100%', height: 300, backgroundColor: '#1e293b', padding: '1rem', borderRadius: '8px' }}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={telemetry.history}>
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
