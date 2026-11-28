import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthContext.jsx";

/** Canvas-style frame: navy left rail + content. Shared by student and teacher pages. */
export default function Shell({ title, children }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const home = user.role === "teacher" ? "/teacher" : "/student";

  return (
    <div className="shell">
      <nav className="rail" aria-label="Main">
        <div className="rail-brand">CalcAI<span>-Assess</span></div>
        <Link to={home}>{user.role === "teacher" ? "Class overview" : "Chapters"}</Link>
        <Link to="/profile">Profile</Link>
        <Link to="/mfa">Security (MFA)</Link>
        <div className="rail-user">
          <strong>{user.full_name}</strong>
          <span>{user.role}</span>
          <button className="link-btn" onClick={() => { logout(); navigate("/login"); }}>
            Sign out
          </button>
        </div>
      </nav>
      <main className="content">
        <h1>{title}</h1>
        {children}
      </main>
    </div>
  );
}
