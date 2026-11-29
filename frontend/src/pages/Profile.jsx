import { useEffect, useState } from "react";
import { api } from "../api.js"
import Shell from "../components/Shell.jsx";

export default function ProfilePage() {
	const [user, setUser] = useState({});
	const [error, setError] = useState("");
	useEffect(() => {
		api("/profile")
			.then((val) => setUser(val))
			.catch((e) => setError(e.message));
  	}, []);

	function change_profile_handler(e) {
		e.preventDefault();
		const fd = new FormData(e.target);
		/* the only field allowed to be changed atm is the name; other fields are dummy values */
		const reqBodyObj = {
			id: user.id,
			email: user.email,
			full_name: fd.get("full_name"),
			role: user.role,
			mfa_enabled: user.mfa_enabled
		};

		setError("");

		if (fd.get("full_name") == user.full_name) {
			setError("There are no changes to make!");
			return;
		}

		api("/profile", {method: "PATCH", body: reqBodyObj})
			.then(() => window.location.reload())
			.catch((e) => setError(e.message));
	}

	function change_password_handler(e) {
		e.preventDefault();
		const fd = new FormData(e.target);
		/* the only field allowed to be changed atm is the name; other fields are dummy values */
		const reqBodyObj = {
			old_pass: fd.get("origpass"),
			new_pass: fd.get("newpass"),
		};

		setError("");

		if (fd.get("newpass") != fd.get("confpass")) {
			setError("Passwords don't match!");
			return;
		}

		api("/profile/change-password", {method: "POST", body: reqBodyObj})
			.then(() => window.location.reload())
			.catch((e) => setError(e.message));
	}

	return (
		<Shell title="Profile">
		{error && <p className="error">{error}</p>}
		<form onSubmit={change_profile_handler}>
			<dl className="kv">
				<dt>Name</dt><dd><input type="text" name="full_name" defaultValue={user.full_name} /></dd>
				<dt>Email</dt><dd><input type="text" name="email" defaultValue={user.email} disabled /></dd>
				<dt>Role</dt><dd>{user.role}</dd>
				<dt><input type="submit" value="Update profile" /></dt>
			</dl>
		</form>
		<form onSubmit={change_password_handler}>
			<dl className="kv">
				<dt>Original password</dt><dd><input type="password" name="origpass" /></dd>
				<dt>New pasword</dt><dd><input type="password" name="newpass" /></dd>
				<dt>Confirm password</dt><dd><input type="password" name="confpass" /></dd>
				<dt><input type="submit" value="Change password" /></dt>
			</dl>
		</form>
		</Shell>
	);
}
