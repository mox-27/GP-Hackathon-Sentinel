import { NavLink } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const navItems = [
  { to: '/', icon: '📊', label: 'Dashboard' },
  { to: '/cameras', icon: '📹', label: 'Cameras' },
  { to: '/alerts', icon: '🚨', label: 'Alerts' },
  { to: '/investigations', icon: '🔍', label: 'Investigations' },
  { to: '/watchlists', icon: '📋', label: 'Watchlists' },
  { to: '/health', icon: '💚', label: 'System Health' },
];

export default function Sidebar() {
  const { role } = useAuth();

  return (
    <aside className="app-sidebar">
      <div className="sidebar-brand">
        <h1>SENTINEL</h1>
        <span>Command Center</span>
      </div>

      <nav className="sidebar-nav">
        {navItems.map((item) => {
          if (role === 'VIEWER' && ['/alerts', '/investigations', '/watchlists'].includes(item.to)) {
            return null;
          }
          return (
            <NavLink
            key={item.to}
            to={item.to}
            end={item.to === '/'}
            className={({ isActive }) => `sidebar-link${isActive ? ' active' : ''}`}
          >
            <span className="icon">{item.icon}</span>
              {item.label}
            </NavLink>
          );
        })}
      </nav>

      <div className="sidebar-footer">
        <div className="sidebar-role">
          <span className="role-dot"></span>
          <div>
            <div className="role-label">Logged in as</div>
            <div className="role-name">{role}</div>
          </div>
        </div>
      </div>
    </aside>
  );
}
