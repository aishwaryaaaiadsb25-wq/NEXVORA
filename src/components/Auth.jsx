import { useState } from "react";
import { BookOpen, Bot, Swords, Award, Loader2 } from "lucide-react";
import { api, setToken } from "../api.js";

export default function Auth({ onAuthenticated }) {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({ username: "", password: "", name: "" });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const update = (field) => (event) => setForm((f) => ({ ...f, [field]: event.target.value }));

  const submit = async (event) => {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      const result = mode === "login"
        ? await api.login(form.username.trim(), form.password)
        : await api.register(form.username.trim(), form.password, form.name.trim() || form.username.trim());
      setToken(result.token);
      onAuthenticated(result.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-hero">
        <div className="brand brand-large"><span className="brand-mark">N</span> NEXVORA</div>
        <h1>Learn. Explore. Build. Level Up.</h1>
        <p>An AI-powered, gamified platform with 16 technical courses, 80 lessons, quizzes, Boss Battles, badges and certificates.</p>
        <ul className="auth-points">
          <li><BookOpen size={18} /> Detailed lessons with code, practice and videos</li>
          <li><Bot size={18} /> AI Mentor for study plans and guidance</li>
          <li><Swords size={18} /> Timed Boss Battles that earn XP</li>
          <li><Award size={18} /> Badges and course completion certificates</li>
        </ul>
      </div>

      <form className="auth-card" onSubmit={submit}>
        <div className="tabs" role="tablist">
          <button type="button" role="tab" aria-selected={mode === "login"} className={mode === "login" ? "active" : ""} onClick={() => { setMode("login"); setError(""); }}>Log in</button>
          <button type="button" role="tab" aria-selected={mode === "register"} className={mode === "register" ? "active" : ""} onClick={() => { setMode("register"); setError(""); }}>Create account</button>
        </div>

        {mode === "register" && (
          <label className="field">Your name (shown on certificates)
            <input value={form.name} onChange={update("name")} maxLength={60} placeholder="e.g. Asha Kumar" autoComplete="name" />
          </label>
        )}
        <label className="field">Username
          <input value={form.username} onChange={update("username")} required minLength={3} maxLength={30} autoComplete="username" placeholder="letters, numbers, . _ -" />
        </label>
        <label className="field">Password
          <input type="password" value={form.password} onChange={update("password")} required minLength={6} autoComplete={mode === "login" ? "current-password" : "new-password"} placeholder="at least 6 characters" />
        </label>

        {error && <div className="form-error" role="alert">{error}</div>}

        <button className="btn btn-primary btn-block" disabled={busy}>
          {busy && <Loader2 className="spin" size={16} />} {mode === "login" ? "Log in" : "Create account"}
        </button>
        <p className="muted small center">Your progress is saved to your account, so it stays after logout or refresh.</p>
      </form>
    </div>
  );
}
