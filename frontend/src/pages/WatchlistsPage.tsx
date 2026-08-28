import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { getWatchlists, createWatchlist, addWatchlistEntry, type Watchlist } from '../services/api';
import Header from '../components/Header';

export default function WatchlistsPage() {
  const { authHeader, canManage } = useAuth();
  const [watchlists, setWatchlists] = useState<Watchlist[]>([]);
  const [loading, setLoading] = useState(true);

  // Create form
  const [showCreate, setShowCreate] = useState(false);
  const [newName, setNewName] = useState('');
  const [newDesc, setNewDesc] = useState('');

  // Add entry form
  const [addingTo, setAddingTo] = useState<string | null>(null);
  const [entryPlate, setEntryPlate] = useState('');
  const [entryDesc, setEntryDesc] = useState('');

  const fetchWatchlists = async () => {
    try {
      const res = await getWatchlists(authHeader());
      setWatchlists(res);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchWatchlists(); }, []);

  const handleCreate = async () => {
    if (!newName.trim()) return;
    await createWatchlist(authHeader(), { name: newName, description: newDesc || undefined });
    setNewName(''); setNewDesc(''); setShowCreate(false);
    fetchWatchlists();
  };

  const handleAddEntry = async (watchlistId: string) => {
    if (!entryPlate.trim()) return;
    await addWatchlistEntry(authHeader(), watchlistId, {
      normalized_plate: entryPlate.toUpperCase(),
      description: entryDesc || undefined,
    });
    setEntryPlate(''); setEntryDesc(''); setAddingTo(null);
    fetchWatchlists();
  };

  return (
    <>
      <Header title="Watchlists" />
      <div className="app-content animate-in">
        <div className="page-header">
          <h1 className="page-title">📋 Watchlists</h1>
          {canManage && (
            <button className="btn btn-primary" onClick={() => setShowCreate(!showCreate)}>
              {showCreate ? '✕ Cancel' : '+ New Watchlist'}
            </button>
          )}
        </div>

        {/* Create Watchlist Form */}
        {showCreate && (
          <div className="card mb-4">
            <div className="card-header"><span className="card-title">Create Watchlist</span></div>
            <div className="form-row">
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Name</label>
                <input className="form-input" placeholder="e.g. Stolen Vehicles" value={newName} onChange={e => setNewName(e.target.value)} />
              </div>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Description</label>
                <input className="form-input" placeholder="Optional description" value={newDesc} onChange={e => setNewDesc(e.target.value)} />
              </div>
              <button className="btn btn-primary" onClick={handleCreate}>Create</button>
            </div>
          </div>
        )}

        {loading ? (
          <div className="state-container"><div className="state-icon">⏳</div><div className="state-title">Loading watchlists...</div></div>
        ) : watchlists.length === 0 ? (
          <div className="state-container">
            <div className="state-icon">📋</div>
            <div className="state-title">No watchlists</div>
            <div className="state-message">Create your first watchlist to start monitoring plates.</div>
          </div>
        ) : (
          watchlists.map(wl => (
            <div key={wl.id} className="card mb-4">
              <div className="card-header">
                <div>
                  <span className="card-title">{wl.name}</span>
                  {wl.description && <div className="text-muted" style={{ fontSize: '0.78rem', marginTop: 2 }}>{wl.description}</div>}
                </div>
                <div className="flex items-center gap-3">
                  <span className={`badge badge-${wl.status.toLowerCase() === 'active' ? 'active' : 'offline'}`}>{wl.status}</span>
                  {canManage && (
                    <button className="btn btn-sm btn-secondary" onClick={() => setAddingTo(addingTo === wl.id ? null : wl.id)}>
                      {addingTo === wl.id ? '✕ Cancel' : '+ Add Plate'}
                    </button>
                  )}
                </div>
              </div>

              {/* Add Entry Form */}
              {addingTo === wl.id && (
                <div className="form-row mb-4">
                  <div className="form-group" style={{ flex: 1 }}>
                    <input className="form-input" placeholder="License plate (e.g. GJ01AB1234)" value={entryPlate} onChange={e => setEntryPlate(e.target.value)} />
                  </div>
                  <div className="form-group" style={{ flex: 1 }}>
                    <input className="form-input" placeholder="Description (optional)" value={entryDesc} onChange={e => setEntryDesc(e.target.value)} />
                  </div>
                  <button className="btn btn-primary" onClick={() => handleAddEntry(wl.id)}>Add</button>
                </div>
              )}

              {/* Entries Table */}
              {wl.entries.length === 0 ? (
                <div className="text-muted" style={{ padding: '12px 0', fontSize: '0.85rem' }}>No entries in this watchlist.</div>
              ) : (
                <table className="data-table">
                  <thead>
                    <tr><th>Plate</th><th>Description</th><th>Status</th><th>Added</th></tr>
                  </thead>
                  <tbody>
                    {wl.entries.map(entry => (
                      <tr key={entry.id}>
                        <td><span className="text-mono">{entry.normalized_plate}</span></td>
                        <td>{entry.description || '—'}</td>
                        <td><span className={`badge badge-${entry.status.toLowerCase() === 'active' ? 'active' : 'offline'}`}>{entry.status}</span></td>
                        <td>{new Date(entry.created_at).toLocaleString()}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </div>
          ))
        )}
      </div>
    </>
  );
}
