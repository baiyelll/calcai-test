import { useAuth } from "../auth/AuthContext.jsx";
import Shell from "../components/Shell.jsx";

/** Stubs for pages the teammates will build. Each route is shared by both roles. */
export function MfaPage() {
  const { user } = useAuth();
  return (
    <Shell title="Security (MFA)">
      <div className="todo">
        <p><strong>Not built yet.</strong> Two-factor authentication for {user.role}s goes here.</p>
        <p>Current status: {user.mfa_enabled ? "enabled" : "not enabled"}. See the README, section “Hand-off: MFA”.</p>
      </div>
    </Shell>
  );
}

export function ProfilePage() {
  const { user } = useAuth();
  return (
    <Shell title="Profile">
      <div className="todo">
        <p><strong>Not built yet.</strong> Personal info, password change{user.role === "student" ? " and progress tracking" : " and class settings"} go here.</p>
        <dl className="kv">
          <dt>Name</dt><dd>{user.full_name}</dd>
          <dt>Email</dt><dd>{user.email}</dd>
          <dt>Role</dt><dd>{user.role}</dd>
        </dl>
        <p>See the README, section “Hand-off: Profile”.</p>
      </div>
    </Shell>
  );
}
