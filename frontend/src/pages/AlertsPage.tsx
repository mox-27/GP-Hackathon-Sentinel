import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { getAlerts, acknowledgeAlert, resolveAlert, type AlertItem } from '../services/api';
import Header from '../components/Header';

export default function AlertsPage() {
  const { authHeader, canInvestigate } = useAuth();
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(true);

  const fetchAlerts = async () => {
    try {
      const res = await getAlerts(authHeader(), page, 20);
      setAlerts(res.items);
      setTotal(res.total);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchAlerts(); }, [page]);

  // Auto refresh every 15 seconds
  useEffect(() => {
    const iv = setInterval(fetchAlerts, 15000);
    return () => clearInterval(iv);
  }, [page]);

  const handleAck = async (id: string) => {
    await acknowledgeAlert(authHeader(), id);
    fetchAlerts();
  };

  const handleResolve = async (id: string) => {
    await resolveAlert(authHeader(), id);
    fetchAlerts();
  };

  const totalPages = Math.ceil(total / 20);

  return (
    <>
      <Header title="Alerts" />
      <div className="app-content animate-in">
        <div className="page-header">
          <div>
            <h1 className="page-title">🚨 Alerts</h1>
            <span className="text-muted">{total} total alert{total !== 1 ? 's' : ''}</span>
          </div>
        </div>

        <div className="card">
          {loading ? (
            <div className="state-container"><div className="state-icon">⏳</div><div className="state-title">Loading alerts...</div></div>
          ) : alerts.length === 0 ? (
            <div className="state-container"><div className="state-icon">✅</div><div className="state-title">No alerts</div><div className="state-message">All clear — no watchlist matches detected.</div></div>
          ) : (
            <table className="data-table">
              <thead>
                <tr><th>Severity</th><th>Plate</th><th>Camera</th><th>Confidence</th><th>Status</th><th>Time</th>{canInvestigate && <th>Actions</th>}</tr>
              </thead>
              <tbody>
                {alerts.map(a => (
                  <tr key={a.id}>
                    <td><span className={`severity-dot ${a.severity.toLowerCase()}`}></span> {a.severity}</td>
                    <td><span className="text-mono">{a.plate}</span></td>
                    <td>Camera {a.camera}</td>
                    <td>{(a.confidence * 100).toFixed(0)}%</td>
                    <td><span className={`badge badge-${a.status.toLowerCase()}`}>{a.status}</span></td>
                    <td>{new Date(a.timestamp).toLocaleString()}</td>
                    {canInvestigate && (
                      <td>
                        {a.status === 'NEW' && (
                          <button className="btn btn-sm btn-secondary" onClick={() => handleAck(a.id)}>Acknowledge</button>
                        )}
                        {(a.status === 'NEW' || a.status === 'ACKNOWLEDGED') && (
                          <button className="btn btn-sm btn-primary" onClick={() => handleResolve(a.id)} style={{ marginLeft: 4 }}>Resolve</button>
                        )}
                      </td>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
          )}

          {totalPages > 1 && (
            <div className="pagination">
              <button className="pagination-btn" disabled={page <= 1} onClick={() => setPage(p => p - 1)}>← Prev</button>
              <span className="pagination-info">Page {page} of {totalPages}</span>
              <button className="pagination-btn" disabled={page >= totalPages} onClick={() => setPage(p => p + 1)}>Next →</button>
            </div>
          )}
        </div>
      </div>
    </>
  );
}
