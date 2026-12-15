import { useState } from "react";
import { CheckCircle2, Loader2, XCircle } from "lucide-react";

/**
 * Multiple-choice quiz. All answering happens here; grading is done by the server.
 * onSubmit(answers) must return the server result containing `results`.
 */
export default function QuizRunner({ questions, onSubmit, submitLabel = "Submit answers", disabled, renderOutcome }) {
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const answered = Object.values(answers).filter((v) => v !== undefined && v !== null).length;
  const reviewById = result ? Object.fromEntries(result.results.map((r) => [r.id, r])) : {};

  const submit = async () => {
    setBusy(true);
    setError("");
    try {
      const response = await onSubmit(answers);
      setResult(response);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const retry = () => {
    setAnswers({});
    setResult(null);
  };

  return (
    <div className="quiz">
      {questions.map((q, index) => {
        const review = reviewById[q.id];
        return (
          <fieldset key={q.id} className="question" disabled={Boolean(result) || disabled}>
            <legend><span className="q-number">{index + 1}</span> {q.prompt}</legend>
            <div className="options">
              {q.options.map((option, optionIndex) => {
                let state = "";
                if (review) {
                  if (optionIndex === review.answer_index) state = "correct";
                  else if (optionIndex === review.chosen) state = "wrong";
                }
                return (
                  <label key={optionIndex} className={`option ${answers[q.id] === optionIndex ? "selected" : ""} ${state}`}>
                    <input
                      type="radio"
                      name={q.id}
                      checked={answers[q.id] === optionIndex}
                      onChange={() => setAnswers((a) => ({ ...a, [q.id]: optionIndex }))}
                    />
                    <span>{option}</span>
                    {state === "correct" && <CheckCircle2 size={18} />}
                    {state === "wrong" && <XCircle size={18} />}
                  </label>
                );
              })}
            </div>
            {review && (
              <div className={`explanation ${review.correct ? "ok" : "bad"}`}>
                <strong>{review.correct ? "Correct." : review.chosen === null || review.chosen === undefined ? "Not answered." : "Not quite."}</strong> {review.explanation}
              </div>
            )}
          </fieldset>
        );
      })}

      {error && <div className="form-error" role="alert">{error}</div>}

      {!result ? (
        <div className="quiz-actions">
          <span className="muted small">{answered} of {questions.length} answered</span>
          <button className="btn btn-primary" onClick={submit} disabled={busy || disabled || answered === 0}>
            {busy && <Loader2 className="spin" size={16} />} {submitLabel}
          </button>
        </div>
      ) : (
        <div className="quiz-actions">
          <span className={result.passed ? "pass-text" : "fail-text"}>
            {result.correct} of {result.total} correct
          </span>
        </div>
      )}
      {result && renderOutcome && renderOutcome(result, retry)}
    </div>
  );
}
