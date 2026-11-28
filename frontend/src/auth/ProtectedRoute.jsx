import { Navigate } from "react-router-dom";
import { useAuth } from "./AuthContext.jsx";

export const homeFor = (role) => (role === "teacher" ? "/teacher" : "/student");

/** Wrap a page. `role` (optional) restricts it to one role; others get sent to their own home. */
export default function ProtectedRoute({ role, children }) {
  const { user, loading } = useAuth();
  if (loading) return <p className="center-note">Loading…</p>;
  if (!user) return <Navigate to="/login" replace />;
  if (role && user.role !== role) return <Navigate to={homeFor(user.role)} replace />;
  return children;
}
