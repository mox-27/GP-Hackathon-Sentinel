import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { searchEvents, getTimeline, type EventItem, type TimelineItem } from '../services/api';
import Header from '../components/Header';

export default function InvestigationsPage() {
  const { authHeader } = useAuth();
  const [plate, setPlate] = useState('');
  const [events, setEvents] = useState<EventItem[]>([]);
  const [timeline, setTimeline] = useState<TimelineItem[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);
  const [view, setView] = useState<'events' | 'timeline'>('events');

  const handleSearch = async () => {
    if (!plate.trim()) return;
    setLoading(true);
    setSearched(true);
    try {
      const [evtRes, tlRes] = await Promise.allSettled([
        searchEvents(authHeader(), { plate: plate.toUpperCase(), size: '50' }),
        getTimeline(authHeader(), plate.toUpperCase()),
      ]);
      if (evtRes.status === 'fulfilled') {
        setEvents(evtRes.value.items);
        setTotal(evtRes.value.total);
      }
      if (tlRes.status === 'fulfilled') {
        setTimeline(tlRes.value);
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Header title="Investigations" />
      <div className="app-content animate-in">
        <div className="page-header">
          <h1 className="page-title">🔍 Vehicle Investigation</h1>
        </div>

        {/* Search */}
        <div className="card mb-4">
          <div className="card-header">
            <span className="card-title">Plate Search</span>
          </div>
          <div className="form-row">
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">License Plate</label>
              <input
                className="form-input"
                placeholder="e.g. GJ01AB1234"
                value={plate}
                onChange={e => setPlate(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleSearch()}
              />
            </div>
            <button className="btn btn-primary" onClick={handleSearch} disabled={loading}>
              {loading ? '⟳ Searching...' : '🔍 Search'}
            </button>
          </div>
        </div>

        {searched && !loading && (
          <>
            {/* View toggle */}
            <div className="flex items-center gap-3 mb-4">
              <button className={`btn ${view === 'events' ? 'btn-primary' : 'btn-secondary'}`} onClick={() => setView('events')}>
                📋 Events ({total})
              </button>
              <button className={`btn ${view === 'timeline' ? 'btn-primary' : 'btn-secondary'}`} onClick={() => setView('timeline')}>
                ⏱️ Timeline ({timeline.length})
              </button>
            </div>

            {view === 'events' && (
              <div className="card">
                <div className="card-header">
                  <span className="card-title">Search Results</span>
                  <span className="text-muted">{total} event{total !== 1 ? 's' : ''}</span>
                </div>
                {events.length === 0 ? (
                  <div className="state-container"><div className="state-icon">📭</div><div className="state-title">No events found</div><div className="state-message">No intelligence events match the plate "{plate.toUpperCase()}".</div></div>
                ) : (
                  <table className="data-table">
                    <thead>
                      <tr><th>Type</th><th>Plate</th><th>Camera</th><th>Confidence</th><th>Source</th><th>Time</th></tr>
                    </thead>
                    <tbody>
                      {events.map(e => (
                        <tr key={e.event_id}>
                          <td><span className={`badge badge-${e.event_type === 'VEHICLE_OBSERVED' ? 'new' : 'active'}`}>{e.event_type}</span></td>
                          <td><span className="text-mono">{e.payload?.plate || '—'}</span></td>
                          <td>Camera {e.camera_id}</td>
                          <td>{e.payload?.confidence ? (e.payload.confidence * 100).toFixed(0) + '%' : '—'}</td>
                          <td>{e.source}</td>
                          <td>{new Date(e.timestamp).toLocaleString()}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                )}
              </div>
            )}

            {view === 'timeline' && (
              <div className="card">
                <div className="card-header">
                  <span className="card-title">Vehicle Timeline — {plate.toUpperCase()}</span>
                </div>
                {timeline.length === 0 ? (
                  <div className="state-container"><div className="state-icon">📭</div><div className="state-title">No timeline data</div></div>
                ) : (
                  <div className="timeline">
                    {timeline.map((t, i) => (
                      <div key={i} className="timeline-item">
                        <div className="timeline-time">{new Date(t.timestamp).toLocaleString()}</div>
                        <div className="timeline-camera">Camera {t.camera}</div>
                        {t.plate && <div className="timeline-plate">{t.plate}</div>}
                        {t.confidence != null && (
                          <div className="timeline-confidence">Confidence: {(t.confidence * 100).toFixed(0)}% • {t.event_type}</div>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </>
        )}
      </div>
    </>
  );
}
