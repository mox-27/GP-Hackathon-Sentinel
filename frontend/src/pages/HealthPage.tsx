import { useState, useEffect } from 'react';
import { getHealth, getStreamStatus, getCameras, getCameraHealth, type Camera } from '../services/api';
import Header from '../components/Header';
import { useAuth } from '../context/AuthContext';

export default function HealthPage() {
  const { authHeader } = useAuth();
  const [health, setHealth] = useState<any>(null);
  const [streamStatus, setStreamStatus] = useState<any>(null);
  const [cameras, setCameras] = useState<Camera[]>([]);
  const [cameraHealths, setCameraHealths] = useState<Record<string, any>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchAll = async () => {
    try {
      const [h, ss, cams] = await Promise.allSettled([
        getHealth(),
        getStreamStatus(authHeader()),
        getCameras(authHeader()),
      ]);
      if (h.status === 'fulfilled') setHealth(h.value);
      else setError('Backend unreachable');
      if (ss.status === 'fulfilled') setStreamStatus(ss.value);
      if (cams.status === 'fulfilled') setCameras(cams.value.items);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAll();
    const iv = setInterval(fetchAll, 30000);
    return () => clearInterval(iv);
  }, []);

  const loadCameraHealth = async (id: string) => {
    try {
      const h = await getCameraHealth(authHeader(), id);
      setCameraHealths(prev => ({ ...prev, [id]: h }));
    } catch (e: any) {
      setCameraHealths(prev => ({ ...prev, [id]: { error: e.message } }));
    }
  };

  return (
    <>
      <Header title="System Health" />
      <div className="app-content animate-in">
        <div className="page-header">
          <h1 className="page-title">💚 System Health</h1>
        </div>

        {loading ? (
          <div className="state-container"><div className="state-icon">⏳</div><div className="state-title">Loading health status...</div></div>
        ) : (
          <>
            {/* Backend Health */}
            <div className="kpi-grid">
              <div className={`kpi-card ${health ? 'green' : 'red'}`}>
                <div className="kpi-icon">🖥️</div>
                <div className="kpi-label">Backend</div>
                <div className="kpi-value" style={{ fontSize: '1.4rem' }}>{health?.status === 'ok' ? '● ONLINE' : '● DOWN'}</div>
              </div>
              <div className="kpi-card blue">
                <div className="kpi-icon">📹</div>
                <div className="kpi-label">Registered Cameras</div>
                <div className="kpi-value">{cameras.length}</div>
              </div>
              <div className="kpi-card green">
                <div className="kpi-icon">🟢</div>
                <div className="kpi-label">Live Cameras</div>
                <div className="kpi-value">{cameras.filter(c => c.live).length}</div>
              </div>
            </div>

            {/* Stream Manager Status */}
            {streamStatus && (
              <div className="card mb-4">
                <div className="card-header">
                  <span className="card-title">Stream Manager</span>
                </div>
                <pre style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', whiteSpace: 'pre-wrap', wordBreak: 'break-all' }}>
                  {JSON.stringify(streamStatus, null, 2)}
                </pre>
              </div>
            )}

            {/* Per-Camera Health */}
            <div className="card">
              <div className="card-header">
                <span className="card-title">Camera Stream Health</span>
              </div>
              <table className="data-table">
                <thead>
                  <tr><th>Camera</th><th>Name</th><th>Status</th><th>Actions</th></tr>
                </thead>
                <tbody>
                  {cameras.slice(0, 20).map(c => (
                    <tr key={c.id}>
                      <td className="text-mono">{c.id}</td>
                      <td>{c.name || '—'}</td>
                      <td><span className={`badge ${c.live ? 'badge-online' : 'badge-offline'}`}>{c.live ? '● Online' : '● Offline'}</span></td>
                      <td>
                        <button className="btn btn-sm btn-secondary" onClick={() => loadCameraHealth(c.id)}>Check Health</button>
                        {cameraHealths[c.id] && (
                          <span className="text-muted" style={{ marginLeft: 8, fontSize: '0.72rem' }}>
                            {cameraHealths[c.id].error ? `Error: ${cameraHealths[c.id].error}` : JSON.stringify(cameraHealths[c.id]).slice(0, 80)}
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </div>
    </>
  );
}
