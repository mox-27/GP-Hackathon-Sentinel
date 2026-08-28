import { useAuth } from '../context/AuthContext';

const roles = [
  { role: 'ADMIN', icon: '🛡️', label: 'Administrator', desc: 'Full system access, watchlist & user management' },
  { role: 'INVESTIGATOR', icon: '🔍', label: 'Investigator', desc: 'Search, timeline, watchlist management, alerts' },
  { role: 'OPERATOR', icon: '📡', label: 'Operator', desc: 'Camera management, alert acknowledgement' },
  { role: 'VIEWER', icon: '👁️', label: 'Viewer', desc: 'Read-only access to dashboards and reports' },
];

export default function LoginPage() {
  const { login } = useAuth();

  return (
    <div className="login-page">
      <div className="login-container animate-in">
        <h1 className="login-title">SENTINEL</h1>
        <p className="login-subtitle">Gujarat Police CCTV Intelligence Platform — Select your role to continue</p>
        <div className="role-grid">
          {roles.map((r) => (
            <div key={r.role} className="role-card" onClick={() => login(r.role)}>
              <div className="role-icon">{r.icon}</div>
              <div className="role-name">{r.label}</div>
              <div className="role-desc">{r.desc}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
