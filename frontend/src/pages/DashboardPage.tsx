import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { getCameras, getAlerts, getEvents, type Camera, type AlertItem, type EventItem } from '../services/api';
import Header from '../components/Header';

export default function DashboardPage() {
  const { authHeader } = useAuth();
  const [cameras, setCameras] = useState<Camera[]>([]);
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [events, setEvents] = useState<EventItem[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchData = async () => {
    try {
      const [camRes, alertRes, evtRes] = await Promise.allSettled([
        getCameras(authHeader()),
        getAlerts(authHeader(), 1, 10),
        getEvents(authHeader(), { limit: '10' }),
      ]);
      if (camRes.status === 'fulfilled') setCameras(camRes.value.items);
      if (alertRes.status === 'fulfilled') setAlerts(alertRes.value.items);
      if (evtRes.status === 'fulfilled') setEvents(evtRes.value);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    const iv = setInterval(fetchData, 30000);
    return () => clearInterval(iv);
  }, []);

  const onlineCameras = cameras.filter(c => c.live === true).length;
  const offlineCameras = cameras.filter(c => c.live === false).length;
  const activeAlerts = alerts.filter(a => a.status === 'NEW').length;

  if (loading) {
    return (
      <>
        <Header title="Dashboard" />
        <div className="app-content">
          <div className="state-container"><div className="state-icon">⏳</div><div className="state-title">Loading...</div></div>
        </div>
      </>
    );
  }

  return (
    <>
      <Header title="Dashboard" />
      <div className="app-content animate-in">
        {/* KPI Cards */}
        <div className="kpi-grid">
          <div className="kpi-card blue">
            <div className="kpi-icon">📹</div>
            <div className="kpi-label">Total Cameras</div>
            <div className="kpi-value">{cameras.length}</div>
          </div>
          <div className="kpi-card green">
            <div className="kpi-icon">🟢</div>
            <div className="kpi-label">Online</div>
            <div className="kpi-value">{onlineCameras}</div>
          </div>
          <div className="kpi-card red">
            <div className="kpi-icon">🔴</div>
            <div className="kpi-label">Offline</div>
            <div className="kpi-value">{offlineCameras}</div>
          </div>
          <div className="kpi-card amber">
            <div className="kpi-icon">🚨</div>
            <div className="kpi-label">Active Alerts</div>
            <div className="kpi-value">{activeAlerts}</div>
          </div>
          <div className="kpi-card purple">
            <div className="kpi-icon">🧠</div>
            <div className="kpi-label">Recent Events</div>
            <div className="kpi-value">{events.length}</div>
          </div>
        </div>

        {/* Recent Alerts */}
        <div className="card mb-4">
          <div className="card-header">
            <span className="card-title">Recent Alerts</span>
          </div>
          {alerts.length === 0 ? (
            <div className="state-container"><div className="state-icon">✅</div><div className="state-message">No alerts</div></div>
          ) : (
            <table className="data-table">
              <thead>
                <tr><th>Severity</th><th>Plate</th><th>Camera</th><th>Status</th><th>Time</th></tr>
              </thead>
              <tbody>
                {alerts.slice(0, 5).map(a => (
                  <tr key={a.id}>
                    <td><span className={`severity-dot ${a.severity.toLowerCase()}`}></span> {a.severity}</td>
                    <td><span className="text-mono">{a.plate}</span></td>
                    <td>Camera {a.camera}</td>
                    <td><span className={`badge badge-${a.status.toLowerCase()}`}>{a.status}</span></td>
                    <td>{new Date(a.timestamp).toLocaleString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>

        {/* Recent Events */}
        <div className="card">
          <div className="card-header">
            <span className="card-title">Recent Intelligence Events</span>
          </div>
          {events.length === 0 ? (
            <div className="state-container"><div className="state-icon">📭</div><div className="state-message">No events yet</div></div>
          ) : (
            <table className="data-table">
              <thead>
                <tr><th>Type</th><th>Plate</th><th>Camera</th><th>Confidence</th><th>Time</th></tr>
              </thead>
              <tbody>
                {events.slice(0, 8).map(e => (
                  <tr key={e.event_id}>
                    <td><span className={`badge badge-${e.event_type === 'VEHICLE_OBSERVED' ? 'new' : 'active'}`}>{e.event_type}</span></td>
                    <td><span className="text-mono">{e.payload?.plate || '—'}</span></td>
                    <td>Camera {e.camera_id}</td>
                    <td>{e.payload?.confidence ? (e.payload.confidence * 100).toFixed(0) + '%' : '—'}</td>
                    <td>{new Date(e.timestamp).toLocaleString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>
    </>
  );
}
