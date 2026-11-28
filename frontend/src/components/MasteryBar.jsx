export default function MasteryBar({ value }) {
  return (
    <div className="bar" role="img" aria-label={`${Math.round(value)}% mastery`}>
      <div className="bar-fill" style={{ width: `${value}%` }} />
    </div>
  );
}
