import { useMemo, useState } from "react";
import { Award, CheckCircle2, ChevronRight, Circle, Lock, Search, Trophy } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { ErrorBox, Icon, Loading, PageHeader, ProgressBar } from "./ui.jsx";

const FILTERS = [["all", "All"], ["progress", "In progress"], ["new", "Not started"], ["done", "Completed"]];

export function CourseList() {
  const { data, error, loading, reload } = useApi(() => api.courses(), "courses");
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState("all");

  const visible = useMemo(() => {
    if (!data) return [];
    const text = query.trim().toLowerCase();
    return data.filter((c) => {
      if (text && !`${c.name} ${c.description}`.toLowerCase().includes(text)) return false;
      if (filter === "done") return c.completed;
      if (filter === "progress") return c.completed_lessons > 0 && !c.completed;
      if (filter === "new") return c.completed_lessons === 0;
      return true;
    });
  }, [data, query, filter]);

  if (loading) return <Loading text="Loading courses..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  return (
    <div className="stack">
      <PageHeader title="Courses" subtitle="16 technical courses, 5 lessons each. Learn, practise, pass the quizzes and earn your certificate." />
      <div className="toolbar">
        <label className="search">
          <Search size={16} />
          <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search courses..." aria-label="Search courses" />
        </label>
        <div className="chips">
          {FILTERS.map(([key, label]) => (
            <button key={key} className={`chip ${filter === key ? "active" : ""}`} onClick={() => setFilter(key)}>{label}</button>
          ))}
        </div>
      </div>
      {visible.length === 0 ? (
        <div className="center-note">No courses match your search.</div>
      ) : (
        <div className="grid course-grid">
          {visible.map((course) => (
            <a key={course.id} className="course-card" href={`#/courses/${course.id}`} style={{ "--accent": course.color }}>
              <div className="course-card-top">
                <div className="course-icon"><Icon name={course.icon} size={24} /></div>
                {course.completed && <span className="pill pill-green"><Award size={12} /> Completed</span>}
              </div>
              <h3>{course.name}</h3>
              <p className="muted small clamp">{course.description}</p>
              <ProgressBar value={course.progress} color={course.color} label={`${course.name} progress`} />
              <span className="small muted">{course.completed_lessons}/{course.lesson_count} lessons - {course.level}</span>
            </a>
          ))}
        </div>
      )}
    </div>
  );
}

export function CourseDetail({ courseId }) {
  const { data: course, error, loading, reload } = useApi(() => api.course(courseId), `course-${courseId}`);

  if (loading) return <Loading text="Loading course..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  const requirements = [
    { done: course.all_lessons_done, text: `Complete all ${course.lesson_count} lessons (${course.completed_lessons}/${course.lesson_count})` },
    { done: Boolean(course.final_passed_at), text: course.final_best != null ? `Pass the final assessment with 70% or more (best: ${course.final_best}%)` : "Pass the final assessment with 70% or more" },
    { done: Boolean(course.certificate_id), text: "Download your completion certificate" },
  ];

  return (
    <div className="stack" style={{ "--accent": course.color }}>
      <nav className="breadcrumb"><a href="#/courses">Courses</a> <ChevronRight size={14} /> <span>{course.name}</span></nav>

      <section className="course-hero">
        <div className="course-icon big"><Icon name={course.icon} size={32} /></div>
        <div className="grow">
          <h1>{course.name}</h1>
          <p className="muted">{course.description}</p>
          <ProgressBar value={course.progress} color={course.color} label="Course progress" />
          <span className="small muted">{course.completed_lessons}/{course.lesson_count} lessons completed - {course.level}</span>
        </div>
        {course.completed && <span className="pill pill-green big-pill"><Trophy size={14} /> Course completed</span>}
      </section>

      <div className="grid two-col wide-left">
        <section className="panel">
          <h2>Lessons</h2>
          <ol className="lesson-list">
            {course.lessons.map((lesson) => (
              <li key={lesson.id}>
                <a className="lesson-row" href={`#/courses/${course.id}/${lesson.id}`}>
                  <span className={`lesson-status ${lesson.completed ? "done" : ""}`}>
                    {lesson.completed ? <CheckCircle2 size={22} /> : <Circle size={22} />}
                  </span>
                  <span className="grow">
                    <strong>{lesson.position}. {lesson.title}</strong>
                    <small className="muted">{lesson.summary}</small>
                  </span>
                  <span className="lesson-meta">
                    <span className="pill">{lesson.difficulty}</span>
                    <span className="pill pill-amber">{lesson.xp} XP</span>
                  </span>
                </a>
              </li>
            ))}
          </ol>
        </section>

        <aside className="stack">
          <section className="panel">
            <h2>Course requirements</h2>
            <ul className="checklist">
              {requirements.map((item) => (
                <li key={item.text} className={item.done ? "done" : ""}>
                  {item.done ? <CheckCircle2 size={18} /> : <Circle size={18} />} <span>{item.text}</span>
                </li>
              ))}
            </ul>
          </section>

          <section className="panel">
            <h2>Final assessment</h2>
            <p className="muted small">{course.final_questions} questions drawn from this course. Pass with 70% to unlock the course badge and certificate. +100 XP the first time.</p>
            {course.final_unlocked ? (
              <a className="btn btn-primary btn-block" href={`#/courses/${course.id}/final`}>{course.final_passed_at ? "Retake assessment" : "Start final assessment"}</a>
            ) : (
              <button className="btn btn-block" disabled><Lock size={16} /> Complete all lessons to unlock</button>
            )}
            {course.certificate_id ? (
              <a className="btn btn-gold btn-block" href={`#/courses/${course.id}/certificate`}><Award size={16} /> View certificate</a>
            ) : (
              <button className="btn btn-block" disabled><Award size={16} /> Certificate locked</button>
            )}
          </section>
        </aside>
      </div>
    </div>
  );
}
