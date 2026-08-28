import { useState, useEffect } from 'react';
import { getCameras, syncCameras, startStream, stopStream, setupDemo, type Camera } from '../services/api';
import Header from '../components/Header';
import { useAuth } from '../context/AuthContext';

export default function CamerasPage() {
  const [cameras, setCameras] = useState<Camera[]>([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('');
  const [syncing, setSyncing] = useState(false);
  const [viewingCamera, setViewingCamera] = useState<Camera | null>(null);
  const [viewAnnotated, setViewAnnotated] = useState(false);
  const { authHeader, canManage, canInvestigate } = useAuth();

  const fetchCameras = async () => {
    try {
      const res = await getCameras(authHeader());
      setCameras(res.items);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchCameras(); }, []);

  const handleSync = async () => {
    setSyncing(true);
    try {
      await syncCameras(authHeader());
      await fetchCameras();
    } finally {
      setSyncing(false);
    }
  };

  const handleDemoSetup = async () => {
    setSyncing(true);
    try {
      await setupDemo(authHeader());
      await fetchCameras();
    } finally {
      setSyncing(false);
    }
  };

  const handleStart = async (id: string) => {
    await startStream(authHeader(), id);
    // Refresh after a moment
    setTimeout(fetchCameras, 1000);
  };

  const handleStop = async (id: string) => {
    await stopStream(authHeader(), id);
    setTimeout(fetchCameras, 1000);
  };

  const filtered = cameras.filter(c =>
    !filter ||
    (c.name || '').toLowerCase().includes(filter.toLowerCase()) ||
    (c.location || '').toLowerCase().includes(filter.toLowerCase()) ||
    c.id.includes(filter)
  );

  if (loading) {
    return (
      <>
        <Header title="Cameras" />
        <div className="app-content">
          <div className="state-container"><div className="state-icon">⏳</div><div className="state-title">Loading cameras...</div></div>
        </div>
      </>
    );
  }

  return (
    <>
      <Header title="Cameras" />
      <div className="app-content animate-in">
        <div className="page-header">
          <div className="search-bar" style={{ maxWidth: 360 }}>
            <span className="search-icon">🔎</span>
            <input placeholder="Search cameras..." value={filter} onChange={e => setFilter(e.target.value)} />
          </div>
          {canManage && (
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button className="btn btn-secondary" onClick={handleDemoSetup} disabled={syncing}>
                🎬 Demo Data
              </button>
              <button className="btn btn-primary" onClick={handleSync} disabled={syncing}>
                {syncing ? '⟳ Syncing...' : '🔄 Sync Cameras'}
              </button>
            </div>
          )}
        </div>

        {filtered.length === 0 ? (
          <div className="state-container">
            <div className="state-icon">📹</div>
            <div className="state-title">No cameras found</div>
            <div className="state-message">Try syncing cameras from the Sentinel API or adjust your search filter.</div>
          </div>
        ) : (
          <div className="camera-grid">
            {filtered.map(cam => (
              <div key={cam.id} className="camera-card">
                <div className="camera-card-header">
                  <div>
                    <div className="camera-name">{cam.name || `Camera ${cam.id}`}</div>
                    <div className="camera-id">ID: {cam.id}</div>
                  </div>
                  <span className={`badge ${cam.live ? 'badge-online' : cam.stream_status && cam.stream_status !== 'STOPPED' ? 'badge-reconnecting' : 'badge-offline'}`}>
                    {cam.live ? '● Online' : cam.stream_status && cam.stream_status !== 'STOPPED' ? `● ${cam.stream_status}` : '● Offline'}
                  </span>
                </div>
                <div className="camera-details">
                  <div className="camera-detail-row">
                    <span>Location</span>
                    <span>{cam.location || '—'}</span>
                  </div>
                  <div className="camera-detail-row">
                    <span>Resolution</span>
                    <span>{cam.width && cam.height ? `${cam.width}×${cam.height}` : '—'}</span>
                  </div>
                  <div className="camera-detail-row">
                    <span>FPS</span>
                    <span>{cam.fps ?? '—'}</span>
                  </div>
                  <div className="camera-detail-row">
                    <span>Codec</span>
                    <span>{cam.codec || '—'}</span>
                  </div>
                </div>
                <div className="camera-actions">
                  {canInvestigate && (
                    <>
                      <button className="btn btn-sm btn-primary" onClick={() => handleStart(cam.id)}>▶ Start</button>
                      <button className="btn btn-sm btn-danger" onClick={() => handleStop(cam.id)}>⏹ Stop</button>
                    </>
                  )}
                  <button className="btn btn-sm btn-secondary" onClick={() => setViewingCamera(cam)} disabled={cam.stream_status !== 'RUNNING'}>👁️ View</button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {viewingCamera && (
        <div className="modal-overlay" onClick={() => setViewingCamera(null)}>
          <div className="modal-content" onClick={e => e.stopPropagation()}>
            <div className="modal-header">
              <div className="modal-title">Live Feed — {viewingCamera.name || `Camera ${viewingCamera.id}`}</div>
              <div className="stream-toggle">
                <button className={`toggle-btn ${!viewAnnotated ? 'active' : ''}`} onClick={() => setViewAnnotated(false)}>RAW STREAM</button>
                <button className={`toggle-btn ${viewAnnotated ? 'active' : ''}`} onClick={() => setViewAnnotated(true)}>INTELLIGENCE</button>
              </div>
              <button className="modal-close" onClick={() => setViewingCamera(null)}>✕</button>
            </div>
            <div className="modal-body">
              <img className="stream-img" src={`/api/cameras/${viewingCamera.id}/stream?annotated=${viewAnnotated}`} alt="Live stream" />
            </div>
          </div>
        </div>
      )}
    </>
  );
}
