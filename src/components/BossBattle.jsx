import { useEffect, useEffectEvent, useRef, useState } from "react";
import { CheckCircle2, Clock, Flame, Loader2, Shield, Skull, Swords, Trophy, XCircle } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { useToast } from "../toast-context.js";
import { formatDate, formatTime } from "../format.js";
import { ErrorBox, Loading, PageHeader, ProgressBar } from "./ui.jsx";

function Menu({ onStart, starting }) {
  const { data, error, loading, reload } = useApi(() => api.battleHistory(), "battle-history");
  if (loading) return <Loading text="Loading Boss Battle..." />;
  if (error) return <ErrorBox error={error} onRetry={reload} />;

  return (
    <div className="stack">
      <PageHeader title="Boss Battle" subtitle="A timed quiz drawn from every course. 30 seconds per question. Win with 70% or more." />
      <section className="grid two-col">
        {[5, 10].map((count) => (
          <div key={count} className="panel battle-option">
            <div className="battle-icon">{count === 5 ? <Swords size={30} /> : <Skull size={30} />}</div>
            <h2>{count === 5 ? "Quick Battle" : "Full Battle"}</h2>
            <p className="muted">{count} questions - {formatTime(count * 30)} total - up to {count * 10 + 25} XP</p>
            <button className="btn btn-primary btn-block" onClick={() => onStart(count)} disabled={starting}>
              {starting === count ? <Loader2 className="spin" size={16} /> : <Swords size={16} />} Fight with {count} questions
            </button>
          </div>
        ))}
      </section>
      <section className="grid stats-grid">
        <div className="mini-stat"><strong>{data.played}</strong><span>Battles played</span></div>
        <div className="mini-stat"><strong>{data.best_score}%</strong><span>Best score</span></div>
        <div className="mini-stat"><strong>{data.perfect}</strong><span>Perfect wins</span></div>
      </section>
      <section className="panel">
        <h2>Battle history</h2>
        {data.battles.length === 0 ? <p className="muted">No battles yet. Your results will be saved here.</p> : (
          <div className="table-wrap">
            <table>
              <thead><tr><th>Date</th><th>Result</th><th>Score</th><th>Correct</th><th>Wrong</th><th>Time</th><th>XP</th></tr></thead>
              <tbody>
                {data.battles.map((b) => (
                  <tr key={b.id}>
                    <td>{formatDate(b.created_at)}</td>
                    <td><span className={`pill ${b.score >= 70 ? "pill-green" : "pill-red"}`}>{b.score >= 70 ? "Victory" : "Defeat"}</span></td>
                    <td>{b.score}%</td><td>{b.correct}/{b.total}</td><td>{b.wrong}</td><td>{formatTime(b.time_taken)}</td><td>+{b.xp_earned}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

function Fight({ battle, onFinished }) {
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState({});
  const [remaining, setRemaining] = useState(battle.time_limit);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [startedAt] = useState(() => Date.now());
  const submittedRef = useRef(false);
  const answersRef = useRef({});

  const submit = async (finalAnswers) => {
    if (submittedRef.current) return;
    submittedRef.current = true;
    setSubmitting(true);
    setError("");
    try {
      const result = await api.submitBattle(battle.token, finalAnswers);
      onFinished(result);
    } catch (err) {
      setError(err.message);
      setSubmitting(false);
    }
  };

  const submitLatest = useEffectEvent(() => submit(answersRef.current));

  useEffect(() => {
    const timer = setInterval(() => {
      const left = battle.time_limit - Math.floor((Date.now() - startedAt) / 1000);
      setRemaining(Math.max(0, left));
      if (left <= 0) {
        clearInterval(timer);
        submitLatest();
      }
    }, 250);
    return () => clearInterval(timer);
  }, [battle.time_limit, startedAt]);

  const question = battle.questions[index];
  const choose = (optionIndex) => {
    const next = { ...answers, [question.id]: optionIndex };
    answersRef.current = next;
    setAnswers(next);
  };
  const answeredCount = Object.keys(answers).length;
  const isLast = index === battle.questions.length - 1;
  const low = remaining <= 15;

  return (
    <div className="stack fight">
      <div className="fight-top">
        <div className="fight-title"><Swords size={20} /> Boss Battle</div>
        <div className={`timer ${low ? "low" : ""}`}><Clock size={16} /> {formatTime(remaining)}</div>
      </div>
      <ProgressBar value={(remaining / battle.time_limit) * 100} color={low ? "#ef4444" : "#22d3ee"} label="Time remaining" />

      <section className="panel">
        <div className="q-meta">Question {index + 1} of {battle.questions.length} - {answeredCount} answered</div>
        <h2 className="fight-question">{question.prompt}</h2>
        <div className="options">
          {question.options.map((option, optionIndex) => (
            <label key={optionIndex} className={`option ${answers[question.id] === optionIndex ? "selected" : ""}`}>
              <input type="radio" name={question.id} checked={answers[question.id] === optionIndex} onChange={() => choose(optionIndex)} disabled={submitting} />
              <span>{option}</span>
            </label>
          ))}
        </div>
        {error && <div className="form-error" role="alert">{error}</div>}
        <div className="quiz-actions">
          <button className="btn" onClick={() => setIndex((i) => i - 1)} disabled={index === 0 || submitting}>Previous</button>
          {isLast ? (
            <button className="btn btn-primary" onClick={() => submit(answers)} disabled={submitting}>
              {submitting && <Loader2 className="spin" size={16} />} Finish battle
            </button>
          ) : (
            <button className="btn btn-primary" onClick={() => setIndex((i) => i + 1)} disabled={submitting}>Next</button>
          )}
        </div>
      </section>
    </div>
  );
}

function Result({ result, onAgain, onMenu }) {
  const victory = result.victory;
  return (
    <div className="stack">
      <section className={`panel result-hero ${victory ? "victory" : "defeat"}`}>
        {victory ? <Trophy size={44} /> : <Shield size={44} />}
        <h1>{victory ? "Victory!" : "Defeated"}</h1>
        <p className="muted">{victory ? "The boss has fallen. Great work!" : "The boss survived this time. Review the answers and fight again."}</p>
        <div className="boss-hp"><span>Boss HP</span><ProgressBar value={100 - result.score} color="#ef4444" label="Boss health" /><span>{100 - result.score}%</span></div>
        <div className="grid stats-grid result-stats">
          <div className="mini-stat"><strong>{result.score}%</strong><span>Score</span></div>
          <div className="mini-stat"><strong>{result.correct}</strong><span>Correct</span></div>
          <div className="mini-stat"><strong>{result.wrong}</strong><span>Wrong</span></div>
          <div className="mini-stat"><strong>{formatTime(result.time_taken)}</strong><span>Time</span></div>
          <div className="mini-stat"><strong>+{result.awarded_xp}</strong><span>XP earned</span></div>
        </div>
        <div className="row center">
          <button className="btn btn-primary" onClick={onAgain}><Flame size={16} /> Fight again</button>
          <button className="btn" onClick={onMenu}>Back to Boss Battle</button>
        </div>
      </section>

      <section className="panel">
        <h2>Answer review</h2>
        <div className="review">
          {result.results.map((r, i) => (
            <div key={r.id} className={`review-item ${r.correct ? "ok" : "bad"}`}>
              <div className="review-head">{r.correct ? <CheckCircle2 size={18} /> : <XCircle size={18} />} <strong>{i + 1}. {r.prompt}</strong></div>
              <p className="small">Your answer: {r.chosen == null ? <em>not answered</em> : r.options[r.chosen]}</p>
              {!r.correct && <p className="small">Correct answer: <strong>{r.options[r.answer_index]}</strong></p>}
              <p className="small muted">{r.explanation}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

export default function BossBattle() {
  const [phase, setPhase] = useState({ name: "menu" });
  const [starting, setStarting] = useState(0);
  const [error, setError] = useState("");
  const [lastCount, setLastCount] = useState(5);
  const toast = useToast();

  const start = async (count) => {
    setStarting(count);
    setError("");
    try {
      const battle = await api.startBattle(count);
      setLastCount(count);
      setPhase({ name: "fight", battle });
    } catch (err) {
      setError(err.message);
    } finally {
      setStarting(0);
    }
  };

  const finished = (result) => {
    toast.push(`Boss Battle ${result.victory ? "won" : "finished"}: +${result.awarded_xp} XP`);
    result.new_badges.forEach((badge) => toast.push(`Badge unlocked: ${badge.name}`, "badge"));
    setPhase({ name: "result", result });
  };

  if (phase.name === "fight") return <Fight key={phase.battle.token} battle={phase.battle} onFinished={finished} />;
  if (phase.name === "result") return <Result result={phase.result} onAgain={() => start(lastCount)} onMenu={() => setPhase({ name: "menu" })} />;
  return (
    <>
      {error && <div className="form-error" role="alert">{error}</div>}
      <Menu onStart={start} starting={starting} />
    </>
  );
}
