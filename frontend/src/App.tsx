import { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [status, setStatus] = useState<string>("Connecting...");

  useEffect(() => {
    fetch("http://localhost:8000/health")
      .then((res) => {
        if (!res.ok) throw new Error("Network response was not ok");
        return res.json();
      })
      .then((data) => {
        if (data.status === "ok") {
          setStatus("Connected");
        } else {
          setStatus("Error: " + JSON.stringify(data));
        }
      })
      .catch((err) => {
        setStatus("Disconnected (" + err.message + ")");
      });
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Sentinel</h1>
        <p>Gujarat Police CCTV Intelligence Platform</p>
        <p>Backend Status: <strong>{status}</strong></p>
      </header>
    </div>
  );
}

export default App;
