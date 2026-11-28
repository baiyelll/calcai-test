import { useEffect, useState } from "react";
import { api } from "../api.js";
import Shell from "../components/Shell.jsx";
import MasteryBar from "../components/MasteryBar.jsx";
import { CHAPTERS } from "../data/stewartChapters.js";

export default function TeacherDashboard() {
  const [students, setStudents] = useState([]);
  const [openId, setOpenId] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api("/teacher/students").then(setStudents).catch((e) => setError(e.message));
  }, []);

  const open = students.find((s) => s.id === openId);

  return (
    <Shell title="Class overview">
      <p className="sub">Mock students for demo purposes. Select a student to see chapter-level progress.</p>
      {error && <p className="error">{error}</p>}

      <table className="students">
        <thead>
          <tr><th>Student</th><th>Email</th><th>Overall mastery</th></tr>
        </thead>
        <tbody>
          {students.map((s) => (
            <tr key={s.id} className={s.id === openId ? "row active" : "row"}>
              <td>
                <button className="link-btn" aria-expanded={s.id === openId}
                        onClick={() => setOpenId(s.id === openId ? null : s.id)}>
                  {s.full_name}
                </button>
              </td>
              <td>{s.email}</td>
              <td className="mastery-cell">
                <MasteryBar value={s.overall_mastery} /> <span>{s.overall_mastery}%</span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {open && (
        <section className="detail">
          <h2>{open.full_name}: progress by chapter</h2>
          <ul className="prog-list">
            {open.progress.map((p) => (
              <li key={p.chapter}>
                <span className="prog-name">
                  {p.chapter}. {CHAPTERS.find((c) => c.n === p.chapter)?.title}
                </span>
                <MasteryBar value={p.mastery} />
                <span className="prog-val">{Math.round(p.mastery)}%</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </Shell>
  );
}
