import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { getHealth } from '../services/api';

export default function Header({ title }: { title: string }) {
  const { logout } = useAuth();
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    const check = () => {
      getHealth()
        .then(() => setConnected(true))
        .catch(() => setConnected(false));
    };
    check();
    const iv = setInterval(check, 30000);
    return () => clearInterval(iv);
  }, []);

  return (
    <header className="app-header">
      <div className="header-left">
        <h2 className="header-title">{title}</h2>
      </div>
      <div className="header-right">
        <div className={`connection-badge ${connected ? 'connected' : 'disconnected'}`}>
          <span className="connection-dot"></span>
          {connected ? 'Connected' : 'Disconnected'}
        </div>
        <button className="btn-logout" onClick={logout}>Logout</button>
      </div>
    </header>
  );
}
