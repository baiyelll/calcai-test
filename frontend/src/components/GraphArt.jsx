// Decorative: a curve with a tangent line — the one memorable element on the login page.
export default function GraphArt() {
  return (
    <svg viewBox="0 0 400 260" className="graph-art" aria-hidden="true">
      <line x1="20" y1="210" x2="380" y2="210" className="ax" />
      <line x1="60" y1="20" x2="60" y2="240" className="ax" />
      <path d="M60 200 C 130 190, 170 60, 240 80 S 340 170, 380 40" className="curve" />
      <line x1="150" y1="125" x2="330" y2="25" className="tangent" />
      <circle cx="240" cy="80" r="5" className="pt" />
    </svg>
  );
}
