import { useState } from "react";
import { ArrowLeft, ArrowRight, CheckCircle2, ChevronRight, Dumbbell, Globe, Lightbulb, ListChecks, PlayCircle, Sparkles, Trophy } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { useToast } from "../toast-context.js";
import { formatDate } from "../format.js";
import { CodeBlock, ErrorBox, Loading, RichText } from "./ui.jsx";
import QuizRunner from "./QuizRunner.jsx";

const LANGUAGES = ["English", "Hindi", "Tamil", "Telugu", "Malayalam", "Kannada", "Bengali", "Marathi", "Urdu"];

const VIDEO_STYLES = [
  { key: "tutorial", label: "Video tutorials", suffix: "", filter: "" },
  { key: "playlist", label: "Full playlists", suffix: " full course", filter: "&sp=EgIQAw%253D%253D" },
  { key: "crash", label: "Crash course", suffix: " crash course", filter: "" },
  { key: "project", label: "Hands-on project", suffix: " project", filter: "" },
];

function youtubeUrl(query, style, language) {
  const languagePart = language === "English" ? "" : ` in ${language}`;
  const search = encodeURIComponent(`${query}${style.suffix}${languagePart}`);
  return `https://www.youtube.com/results?search_query=${search}${style.filter}`;
}

function YouTubePanel({ query }) {
  const [language, setLanguage] = useState("English");
  return (
    <section className="panel">
      <h2><PlayCircle size={20} /> Watch and learn on YouTube</h2>
      <p className="muted small">These links open a YouTube search for this lesson. Pick a language and a style to find a teacher that suits you.</p>
      <label className="field inline">
        <span><Globe size={14} /> Language</span>
        <select value={language} onChange={(e) => setLanguage(e.target.value)}>
          {LANGUAGES.map((l) => <option key={l}>{l}</option>)}
        </select>
      </label>
      <div className="video-links">
        {VIDEO_STYLES.map((style) => (
          <a key={style.key} className="btn" href={youtubeUrl(query, style, language)} target="_blank" rel="noopener noreferrer">
            <PlayCircle size={16} /> {style.label}
          </a>
        ))}
      </div>
    </section>
  );
}

export default function Lesson({ courseId, lessonId }) {
  const { data: lesson, error, loading, reload } = useApi(() => api.lesson(lessonId), `lesson-${lessonId}`);
  const toast = useToast();

  if (loading) return <Loading text="Loading lesson..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;
  if (lesson.course_id !== courseId) return <ErrorBox error={new Error("This lesson belongs to a different course.")} />;

  const submitQuiz = async (answers) => {
    const result = await api.submitLessonQuiz(lesson.id, answers);
    if (result.awarded_xp > 0) toast.push(`+${result.awarded_xp} XP earned!`);
    result.new_badges.forEach((badge) => toast.push(`Badge unlocked: ${badge.name}`, "badge"));
    return result;
  };

  const outcome = (result, retry) => (
    <div className={`outcome ${result.passed ? "outcome-pass" : "outcome-fail"}`}>
      {result.passed ? (
        <>
          <Trophy size={22} />
          <div className="grow">
            <strong>Lesson complete!</strong>
            <p>{result.awarded_xp > 0 ? `You earned ${result.awarded_xp} XP.` : "XP for this lesson was already earned."}{result.course_all_lessons_done ? " All lessons in this course are done. The final assessment is unlocked." : ""}</p>
          </div>
          {result.course_all_lessons_done
            ? <a className="btn btn-primary" href={`#/courses/${lesson.course_id}`}>Go to course</a>
            : lesson.next && <a className="btn btn-primary" href={`#/courses/${lesson.course_id}/${lesson.course_id}-${lesson.next.position}`}>Next lesson <ArrowRight size={16} /></a>}
        </>
      ) : (
        <>
          <Lightbulb size={22} />
          <div className="grow"><strong>Almost there.</strong><p>You need {result.pass_mark} of {result.total} correct. Review the explanations above, re-read the lesson and try again.</p></div>
          <button className="btn" onClick={retry}>Try again</button>
        </>
      )}
    </div>
  );

  return (
    <div className="stack lesson-page" style={{ "--accent": lesson.course_color }}>
      <nav className="breadcrumb">
        <a href="#/courses">Courses</a> <ChevronRight size={14} />
        <a href={`#/courses/${lesson.course_id}`}>{lesson.course_name}</a> <ChevronRight size={14} />
        <span>Lesson {lesson.position}</span>
      </nav>

      <header className="lesson-header">
        <div>
          <p className="eyebrow">{lesson.course_name} - lesson {lesson.position} of {lesson.total_lessons}</p>
          <h1>{lesson.title}</h1>
          <p className="muted">{lesson.summary}</p>
        </div>
        <div className="lesson-badges">
          <span className="pill">{lesson.difficulty}</span>
          <span className="pill pill-amber">{lesson.xp} XP</span>
          {lesson.completed && <span className="pill pill-green"><CheckCircle2 size={12} /> Completed {formatDate(lesson.completed_at)}</span>}
        </div>
      </header>

      <section className="panel">
        <h2><Sparkles size={20} /> Concept and theory</h2>
        <RichText text={lesson.theory} />
      </section>

      <section className="panel">
        <h2>Step-by-step example</h2>
        <CodeBlock code={lesson.code} language={lesson.code_language} />
      </section>

      <div className="grid two-col">
        <section className="panel">
          <h2><Globe size={20} /> Real-world application</h2>
          <p>{lesson.real_world}</p>
        </section>
        <section className="panel">
          <h2><ListChecks size={20} /> Key points</h2>
          <ul className="bullets">{lesson.key_points.map((point) => <li key={point}>{point}</li>)}</ul>
        </section>
      </div>

      <section className="panel practice">
        <h2><Dumbbell size={20} /> Practice exercise</h2>
        <p>{lesson.exercise}</p>
      </section>

      <YouTubePanel query={lesson.youtube_query} />

      <section className="panel">
        <h2>Lesson quiz</h2>
        <p className="muted small">Answer all {lesson.questions.length} questions. Get at least {lesson.pass_mark} correct to complete the lesson and earn {lesson.xp} XP (+10 bonus XP for a perfect score).
          {lesson.best_quiz != null && ` Your best so far: ${lesson.best_quiz}/${lesson.questions.length}.`}</p>
        <QuizRunner key={lesson.id} questions={lesson.questions} onSubmit={submitQuiz} submitLabel="Check answers" renderOutcome={outcome} />
      </section>

      <div className="lesson-nav">
        {lesson.previous
          ? <a className="btn" href={`#/courses/${lesson.course_id}/${lesson.course_id}-${lesson.previous.position}`}><ArrowLeft size={16} /> {lesson.previous.title}</a>
          : <span />}
        {lesson.next
          ? <a className="btn" href={`#/courses/${lesson.course_id}/${lesson.course_id}-${lesson.next.position}`}>{lesson.next.title} <ArrowRight size={16} /></a>
          : <a className="btn" href={`#/courses/${lesson.course_id}`}>Back to course</a>}
      </div>
    </div>
  );
}
