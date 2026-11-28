import { useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthContext.jsx";
import { homeFor } from "../auth/ProtectedRoute.jsx";
import GraphArt from "../components/GraphArt.jsx";

const DEMO = {
  student: { email: "alice@calcai.test", password: "Student123!" },
  teacher: { email: "teacher@calcai.test", password: "Teacher123!" },
};

export default function LoginPage() {
  const { user, login } = useAuth();
  const navigate = useNavigate();
  const [role, setRole] = useState("student");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  if (user) return <Navigate to={homeFor(user.role)} replace />;

  async function onSubmit(e) {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const u = await login(email.trim().toLowerCase(), password, role);
      navigate(homeFor(u.role), { replace: true });
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="login">
      <section className="login-art">
        <h1>Learn calculus by working it out.</h1>
        <p>Guiding questions, adaptive practice and integrity-aware assessment for Calculus I &amp; II.</p>
        <GraphArt />
      </section>

      <section className="login-panel">
        <form onSubmit={onSubmit} className="login-form">
          <h2>Sign in</h2>

          <div className="tabs" role="tablist" aria-label="Account type">
            {["student", "teacher"].map((r) => (
              <button
                key={r} type="button" role="tab" aria-selected={role === r}
                className={role === r ? "tab active" : "tab"}
                onClick={() => { setRole(r); setError(""); }}
              >
                {r === "student" ? "Student" : "Teacher"}
              </button>
            ))}
          </div>

          <label>Email
            <input type="email" value={email} autoComplete="username" required
                   onChange={(e) => setEmail(e.target.value)} />
          </label>
          <label>Password
            <input type="password" value={password} autoComplete="current-password" required
                   onChange={(e) => setPassword(e.target.value)} />
          </label>

          {error && <p className="error" role="alert">{error}</p>}

          <button className="primary" disabled={busy}>
            {busy ? "Signing in…" : `Sign in as ${role}`}
          </button>

          <button type="button" className="link-btn"
                  onClick={() => { setEmail(DEMO[role].email); setPassword(DEMO[role].password); }}>
            Fill demo {role} credentials
          </button>
        </form>
      </section>
    </div>
  );
}
