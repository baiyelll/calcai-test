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
