import { Award, ChevronRight, Trophy } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { useToast } from "../toast-context.js";
import { ErrorBox, Loading } from "./ui.jsx";
import QuizRunner from "./QuizRunner.jsx";

export default function FinalAssessment({ courseId }) {
  const { data, error, loading, reload } = useApi(() => api.startFinal(courseId), `final-${courseId}`);
  const toast = useToast();

  if (loading) return <Loading text="Preparing your assessment..." />;
  if (error) {
    return (
      <div className="stack">
        <ErrorBox error={error} />
        <a className="btn" href={`#/courses/${courseId}`}>Back to course</a>
      </div>
    );
  }

  const submit = async (answers) => {
    const unanswered = Object.fromEntries(data.questions.map((q) => [q.id, answers[q.id] ?? null]));
    const result = await api.submitFinal(courseId, unanswered);
    if (result.awarded_xp > 0) toast.push(`+${result.awarded_xp} XP earned!`);
    result.new_badges.forEach((badge) => toast.push(`Badge unlocked: ${badge.name}`, "badge"));
    return { ...result, passed: result.passed };
  };

  const outcome = (result) => (
    <div className={`outcome ${result.passed ? "outcome-pass" : "outcome-fail"}`}>
      {result.passed ? <Trophy size={22} /> : <Award size={22} />}
      <div className="grow">
        <strong>{result.passed ? `You passed with ${result.score}%!` : `You scored ${result.score}%.`}</strong>
        <p>{result.passed
          ? "Your course badge is unlocked and your certificate is ready."
          : `You need ${result.pass_percent}% to pass. Review the explanations above and retake the assessment with a fresh set of questions.`}</p>
      </div>
      {result.passed
        ? <a className="btn btn-gold" href={`#/courses/${courseId}/certificate`}><Award size={16} /> View certificate</a>
        : <button className="btn" onClick={reload}>Retake with new questions</button>}
    </div>
  );

  return (
    <div className="stack">
      <nav className="breadcrumb"><a href="#/courses">Courses</a> <ChevronRight size={14} /> <a href={`#/courses/${courseId}`}>{data.course_name}</a> <ChevronRight size={14} /> <span>Final assessment</span></nav>
      <div className="page-header">
        <div>
          <h1>{data.course_name}: final assessment</h1>
          <p className="muted">{data.questions.length} questions. You need {data.pass_percent}% to pass. There is no time limit.</p>
        </div>
      </div>
      <section className="panel">
        <QuizRunner key={data.questions.map((q) => q.id).join()} questions={data.questions} onSubmit={submit} submitLabel="Submit assessment" renderOutcome={outcome} />
      </section>
    </div>
  );
}
