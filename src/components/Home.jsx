import { ArrowRight, Bot, Flame, Play, Swords, TrendingUp } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { ErrorBox, Icon, Loading, ProgressBar, StatCard } from "./ui.jsx";

export default function Home() {
  const { data, error, loading, reload } = useApi(() => api.dashboard(), "dashboard");

  if (loading) return <Loading text="Loading your dashboard..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  const { stats, recommended, recent_badges: badges } = data;
  const next = data.continue;
  const levelPct = Math.round((stats.xp_into_level / stats.xp_per_level) * 100);

  return (
    <div className="stack">
      <section className="hero-card">
        <div>
          <p className="eyebrow">Welcome back</p>
          <h1>Hi {data.user.display_name}, ready to level up?</h1>
          <p className="muted">You are Level {stats.level}: <strong>{stats.level_title}</strong></p>
          <div className="level-row">
            <ProgressBar value={levelPct} label="XP to next level" />
            <span className="small muted">{stats.xp_into_level} / {stats.xp_per_level} XP to Level {stats.level + 1}</span>
          </div>
        </div>
        {next ? (
          <a className="continue-card" href={`#/courses/${next.course_id}/${next.id}`}>
            <span className="eyebrow">{stats.lessons_completed ? "Continue learning" : "Start learning"}</span>
            <strong>{next.title}</strong>
            <span className="muted small">{next.course_name} - lesson {next.position} of 5</span>
            <span className="btn btn-primary"><Play size={16} /> {stats.lessons_completed ? "Resume" : "Start"}</span>
          </a>
        ) : (
          <div className="continue-card">
            <strong>All lessons completed!</strong>
            <span className="muted small">Keep sharp with a Boss Battle.</span>
            <a className="btn btn-primary" href="#/boss-battle"><Swords size={16} /> Boss Battle</a>
          </div>
        )}
      </section>

      <section className="grid stats-grid">
        <StatCard icon="zap" label="Total XP" value={stats.total_xp.toLocaleString()} tone="amber" />
        <StatCard icon="flame" label="Day streak" value={stats.streak} hint={`Best: ${stats.longest_streak}`} tone="orange" />
        <StatCard icon="book-open" label="Lessons done" value={`${stats.lessons_completed}/${stats.total_lessons}`} tone="indigo" />
        <StatCard icon="award" label="Courses completed" value={`${stats.courses_completed}/${stats.total_courses}`} tone="green" />
      </section>

      <section>
        <div className="section-head">
          <h2>Recommended courses</h2>
          <a className="link" href="#/courses">All courses <ArrowRight size={14} /></a>
        </div>
        <div className="grid course-grid">
          {recommended.map((course) => (
            <a key={course.id} className="course-card" href={`#/courses/${course.id}`} style={{ "--accent": course.color }}>
              <div className="course-icon"><Icon name={course.icon} size={24} /></div>
              <h3>{course.name}</h3>
              <p className="muted small clamp">{course.description}</p>
              <ProgressBar value={course.progress} color={course.color} label={`${course.name} progress`} />
              <span className="small muted">{course.completed_lessons}/{course.lesson_count} lessons</span>
            </a>
          ))}
        </div>
      </section>

      <section className="grid two-col">
        <div className="panel">
          <h2>Quick access</h2>
          <div className="quick-links">
            <a className="quick" href="#/mentor"><Bot size={20} /><span><strong>AI Mentor</strong><small>Study plans and guidance</small></span></a>
            <a className="quick" href="#/boss-battle"><Swords size={20} /><span><strong>Boss Battle</strong><small>Timed quiz challenge</small></span></a>
            <a className="quick" href="#/progress"><TrendingUp size={20} /><span><strong>My Progress</strong><small>Scores, streaks and history</small></span></a>
          </div>
        </div>
        <div className="panel">
          <h2>Latest achievements</h2>
          {badges.length === 0 ? (
            <p className="muted">Complete your first lesson quiz to earn your first badge.</p>
          ) : (
            <ul className="badge-list">
              {badges.map((badge) => (
                <li key={badge.id}><span className="badge-dot"><Icon name={badge.icon} size={18} /></span><span><strong>{badge.name}</strong><small>{badge.description}</small></span></li>
              ))}
            </ul>
          )}
          <a className="link" href="#/achievements"><Flame size={14} /> See all achievements</a>
        </div>
      </section>
    </div>
  );
}
