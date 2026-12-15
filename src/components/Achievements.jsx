import { useState } from "react";
import { Lock } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { formatDate } from "../format.js";
import { ErrorBox, Icon, Loading, PageHeader, ProgressBar } from "./ui.jsx";

const FILTERS = [["all", "All"], ["earned", "Earned"], ["locked", "Locked"], ["Course", "Course badges"], ["Milestone", "Milestones"]];

export default function Achievements() {
  const { data, error, loading, reload } = useApi(() => api.achievements(), "achievements");
  const [filter, setFilter] = useState("all");

  if (loading) return <Loading text="Loading achievements..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  const badges = data.badges.filter((b) => {
    if (filter === "earned") return b.earned;
    if (filter === "locked") return !b.earned;
    if (filter === "Course" || filter === "Milestone") return b.category === filter;
    return true;
  });

  return (
    <div className="stack">
      <PageHeader title="Achievements" subtitle={`${data.earned} of ${data.total} badges collected. Finish lessons, quizzes, Boss Battles and courses to unlock more.`} />
      <ProgressBar value={(data.earned / data.total) * 100} label="Badges collected" />
      <div className="chips wrap">
        {FILTERS.map(([key, label]) => <button key={key} className={`chip ${filter === key ? "active" : ""}`} onClick={() => setFilter(key)}>{label}</button>)}
      </div>
      <div className="grid badge-grid">
        {badges.map((badge) => (
          <div key={badge.id} className={`badge-card ${badge.earned ? "earned" : "locked"}`} style={badge.color ? { "--accent": badge.color } : undefined}>
            <div className="badge-medal">{badge.earned ? <Icon name={badge.icon} size={26} /> : <Lock size={22} />}</div>
            <strong>{badge.name}</strong>
            <p className="small muted">{badge.description}</p>
            {badge.earned ? (
              <span className="pill pill-green">Earned {formatDate(badge.earned_at)}</span>
            ) : badge.target > 1 ? (
              <div className="badge-progress"><ProgressBar value={(badge.current / badge.target) * 100} label={`${badge.name} progress`} /><span className="small muted">{badge.current}/{badge.target}</span></div>
            ) : (
              <span className="pill">Locked</span>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
