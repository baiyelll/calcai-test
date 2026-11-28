import { createContext, useContext, useEffect, useState } from "react";
import { api, tokenStore } from "../api.js";

const AuthContext = createContext(null);
export const useAuth = () => useContext(AuthContext);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // On page load, restore the session if a token is still stored.
  useEffect(() => {
    if (!tokenStore.get()) return setLoading(false);
    api("/auth/me")
      .then(setUser)
      .catch(() => tokenStore.clear())
      .finally(() => setLoading(false));
  }, []);

  async function login(email, password, role) {
    const data = await api("/auth/login", { method: "POST", body: { email, password, role } });
    // TODO(MFA teammate): if (data.mfa_required) navigate to /mfa/verify instead.
    tokenStore.set(data.access_token);
    setUser(data.user);
    return data.user;
  }

  function logout() {
    tokenStore.clear();
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, loading, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}
