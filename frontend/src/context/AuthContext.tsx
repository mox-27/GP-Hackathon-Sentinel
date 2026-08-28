import { createContext, useContext, useState, useEffect, type ReactNode } from 'react';

interface AuthContextType {
  role: string | null;
  userId: string | null;
  login: (role: string) => void;
  logout: () => void;
  authHeader: () => Record<string, string>;
  canManage: boolean;
  canInvestigate: boolean;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [role, setRole] = useState<string | null>(() => sessionStorage.getItem('sentinel_role'));

  const userId = role ? `mock-${role.toLowerCase()}` : null;

  const login = (r: string) => {
    setRole(r);
    sessionStorage.setItem('sentinel_role', r);
  };

  const logout = () => {
    setRole(null);
    sessionStorage.removeItem('sentinel_role');
  };

  const authHeader = () => {
    if (!role) return {};
    return { Authorization: `Bearer ${role}` };
  };

  const canManage = role === 'ADMIN' || role === 'INVESTIGATOR';
  const canInvestigate = role === 'ADMIN' || role === 'INVESTIGATOR' || role === 'OPERATOR';

  return (
    <AuthContext.Provider value={{ role, userId, login, logout, authHeader, canManage, canInvestigate }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used inside AuthProvider');
  return ctx;
}
