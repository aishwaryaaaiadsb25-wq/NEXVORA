import { Award, CheckCircle2 } from "lucide-react";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { formatDate } from "../format.js";
import { ErrorBox, Icon, Loading, PageHeader, ProgressBar, StatCard } from "./ui.jsx";

function StreakCalendar({ activeDates }) {
  const active = new Set(activeDates);
  const days = [];
  const today = new Date();
  for (let i = 34; i >= 0; i--) {
    const d = new Date(today.getFullYear(), today.getMonth(), today.getDate() - i);
    const iso = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    days.push({ iso, active: active.has(iso) });
  }
  return (
    <div className="streak-grid" aria-label="Learning activity for the last 35 days">
      {days.map((d) => <span key={d.iso} title={`${d.iso}${d.active ? " - active" : ""}`} className={d.active ? "on" : ""} />)}
    </div>
  );
}

export default function Progress() {
  const { data, error, loading, reload } = useApi(() => api.progress(), "progress");
  if (loading) return <Loading text="Loading your progress..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  const { stats } = data;
  const chart = data.xp_by_day.map((d) => ({ day: d.date.slice(5), xp: d.xp }));
  const started = data.courses.filter((c) => c.completed_lessons > 0 || c.completed);

  return (
    <div className="stack">
      <PageHeader title="My Progress" subtitle="Your lessons, quiz scores, XP, streaks and certificates. Everything is saved to your account." />

      <section className="grid stats-grid">
        <StatCard icon="book-open" label="Lessons completed" value={`${stats.lessons_completed}/${stats.total_lessons}`} hint={`${stats.lesson_percentage}% of all lessons`} tone="indigo" />
        <StatCard icon="award" label="Courses completed" value={`${stats.courses_completed}/${stats.total_courses}`} tone="green" />
        <StatCard icon="zap" label="XP earned" value={stats.total_xp.toLocaleString()} hint={`Level ${stats.level} - ${stats.level_title}`} tone="amber" />
        <StatCard icon="flame" label="Current streak" value={`${stats.streak} day${stats.streak === 1 ? "" : "s"}`} hint={`Best: ${stats.longest_streak} - ${stats.active_days} active days`} tone="orange" />
        <StatCard icon="target" label="Quiz accuracy" value={`${stats.quiz_accuracy}%`} hint={`${stats.quiz_correct}/${stats.quiz_total} answers correct`} tone="cyan" />
        <StatCard icon="swords" label="Boss Battles" value={stats.battles_played} hint={`Best score: ${stats.best_battle_score}%`} tone="red" />
      </section>

      <section className="grid two-col">
        <div className="panel">
          <h2>XP in the last 14 days</h2>
          <div className="chart-box">
            <ResponsiveContainer width="100%" height={220}>
              <BarChart data={chart} margin={{ top: 8, right: 8, left: -18, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#263452" vertical={false} />
                <XAxis dataKey="day" stroke="#8997b2" fontSize={11} interval={1} />
                <YAxis stroke="#8997b2" fontSize={11} allowDecimals={false} />
                <Tooltip contentStyle={{ background: "#0e162a", border: "1px solid #263452", borderRadius: 8 }} labelStyle={{ color: "#f8fafc" }} />
                <Bar dataKey="xp" fill="#818cf8" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
        <div className="panel">
          <h2>Learning streak</h2>
          <StreakCalendar activeDates={data.active_dates} />
          <p className="muted small">Each square is a day. Filled squares mean you learned something that day.</p>
        </div>
      </section>

      <section className="panel">
        <h2>Course progress</h2>
        {started.length === 0 ? <p className="muted">You have not started a course yet. <a className="link" href="#/courses">Browse courses</a></p> : (
          <div className="progress-list">
            {started.map((c) => (
              <a key={c.id} className="progress-row" href={`#/courses/${c.id}`} style={{ "--accent": c.color }}>
                <div className="course-icon small"><Icon name={c.icon} size={18} /></div>
                <div className="grow">
                  <div className="row between"><strong>{c.name}</strong><span className="small muted">{c.completed_lessons}/{c.lesson_count} lessons{c.final_best != null ? ` - final ${c.final_best}%` : ""}</span></div>
                  <ProgressBar value={c.progress} color={c.color} label={`${c.name} progress`} />
                </div>
                {c.completed && <CheckCircle2 size={20} className="ok-icon" />}
              </a>
            ))}
          </div>
        )}
      </section>

      <section className="grid two-col">
        <div className="panel">
          <h2>Recent quiz scores</h2>
          {data.quiz_history.length === 0 ? <p className="muted">Complete a lesson quiz to see your scores here.</p> : (
            <ul className="history">
              {data.quiz_history.map((q, i) => (
                <li key={i}>
                  <span className="grow"><strong>{q.title}</strong><small className="muted">{q.kind === "final" ? "Final assessment" : "Lesson quiz"} - {formatDate(q.created_at)}</small></span>
                  <span className={`pill ${q.correct / q.total >= 0.7 ? "pill-green" : "pill-red"}`}>{q.correct}/{q.total}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
        <div className="panel">
          <h2>Certificates</h2>
          {data.certificates.length === 0 ? <p className="muted">Finish a course and pass its final assessment to earn a certificate.</p> : (
            <ul className="history">
              {data.certificates.map((c) => (
                <li key={c.certificate_id}>
                  <span className="grow"><strong>{c.course_name}</strong><small className="muted">{c.certificate_id} - {formatDate(c.issued_at)}</small></span>
                  <a className="btn btn-small btn-gold" href={`#/courses/${c.course_id}/certificate`}><Award size={14} /> View</a>
                </li>
              ))}
            </ul>
          )}
          <h2 className="spaced">Recent Boss Battles</h2>
          {data.recent_battles.length === 0 ? <p className="muted">No battles yet.</p> : (
            <ul className="history">
              {data.recent_battles.map((b) => (
                <li key={b.id}><span className="grow"><strong>{b.correct}/{b.total} correct ({b.score}%)</strong><small className="muted">{formatDate(b.created_at)}</small></span><span className="pill pill-amber">+{b.xp_earned} XP</span></li>
              ))}
            </ul>
          )}
        </div>
      </section>
    </div>
  );
}
