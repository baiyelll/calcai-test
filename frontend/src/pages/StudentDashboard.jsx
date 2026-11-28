import { useEffect, useState } from "react";
import { api } from "../api.js";
import Shell from "../components/Shell.jsx";
import MasteryBar from "../components/MasteryBar.jsx";
import { CHAPTERS } from "../data/stewartChapters.js";

export default function StudentDashboard() {
  const [selected, setSelected] = useState(CHAPTERS[0].n);
  const [progress, setProgress] = useState({});
  const [error, setError] = useState("");

  useEffect(() => {
    api("/student/progress")
      .then((rows) => setProgress(Object.fromEntries(rows.map((r) => [r.chapter, r]))))
      .catch((e) => setError(e.message));
  }, []);

  const ch = CHAPTERS.find((c) => c.n === selected);
  const p = progress[ch.n];

  return (
    <Shell title="Calculus chapters">
      <p className="sub">Stewart, <em>Calculus: Early Transcendentals</em>, 8th edition — chapters 1–11.</p>
      {error && <p className="error">{error}</p>}

      <div className="split">
        <ul className="chapter-list" aria-label="Chapters">
          {CHAPTERS.map((c) => (
            <li key={c.n}>
              <button className={c.n === selected ? "chapter active" : "chapter"}
                      aria-pressed={c.n === selected} onClick={() => setSelected(c.n)}>
                <span className="chapter-no">{c.n}</span>
                <span className="chapter-title">{c.title}</span>
                <MasteryBar value={progress[c.n]?.mastery ?? 0} />
              </button>
            </li>
          ))}
        </ul>

        <article className="detail">
          <h2>Chapter {ch.n}: {ch.title}</h2>
          <p className="sub">
            Mastery {Math.round(p?.mastery ?? 0)}% · {p?.attempted ?? 0} questions attempted
          </p>
          <ol className="sections">
            {ch.sections.map((s, i) => (
              <li key={s}><span className="sec-no">{ch.n}.{i + 1}</span> {s}</li>
            ))}
          </ol>
          {/* TODO(later): "Start Socratic tutor" / "Practice quiz" buttons for this chapter. */}
          <button className="primary" disabled title="Coming with the tutor module">
            Start practice (coming soon)
          </button>
        </article>
      </div>
    </Shell>
  );
}
