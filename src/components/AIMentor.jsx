import { useEffect, useRef, useState } from "react";
import { Bot, Loader2, Send, Trash2, User } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { ErrorBox, Loading, PageHeader, RichText } from "./ui.jsx";

const SUGGESTIONS = [
  "Make me a study plan for 1 hour a day",
  "What should I study next?",
  "Recommend a course for beginners",
  "Explain recursion",
  "How is my progress?",
];

function ModeBadge({ status }) {
  return (
    <div className={`mode-badge ${status.live_ai ? "live" : "local"}`}>
      <span className="dot" />
      <div>
        <strong>{status.live_ai ? "Live AI connected" : "Local study guide"}</strong>
        <small>{status.live_ai ? `Model: ${status.model}` : "Not a live AI model. It answers from NEXVORA lessons and your progress."}</small>
      </div>
    </div>
  );
}

function Message({ message }) {
  const isUser = message.role === "user";
  return (
    <div className={`msg ${isUser ? "user" : "bot"}`}>
      <div className="avatar">{isUser ? <User size={16} /> : <Bot size={16} />}</div>
      <div className="bubble">
        {isUser ? <p>{message.content}</p> : <RichText text={message.content} />}
        {!isUser && message.actions?.length > 0 && (
          <div className="actions">
            {message.actions.map((action) => <a key={action.link + action.label} className="btn btn-small" href={action.link}>{action.label}</a>)}
          </div>
        )}
      </div>
    </div>
  );
}

export default function AIMentor() {
  const status = useApi(() => api.mentorStatus(), "mentor-status");
  const history = useApi(() => api.mentorHistory(), "mentor-history");
  const [added, setAdded] = useState([]);
  const [cleared, setCleared] = useState(false);
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const endRef = useRef(null);

  const messages = [...(cleared ? [] : history.data?.messages || []), ...added];

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages.length, busy]);

  if (status.loading || history.loading) return <Loading text="Starting your AI Mentor..." />;
  if (status.error || history.error) return <ErrorBox error={status.error || history.error} onRetry={() => { status.reload(); history.reload(); }} />;

  const send = async (content) => {
    const message = content.trim();
    if (!message || busy) return;
    setBusy(true);
    setError("");
    setText("");
    setAdded((list) => [...list, { role: "user", content: message }]);
    try {
      const reply = await api.mentorChat(message);
      setAdded((list) => [...list, { role: "assistant", content: reply.reply, actions: reply.actions, mode: reply.mode }]);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const clear = async () => {
    try {
      await api.mentorClear();
      setCleared(true);
      setAdded([]);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="stack mentor-page">
      <PageHeader title="AI Mentor" subtitle="Study plans, course recommendations, topic explanations and what to learn next.">
        {messages.length > 0 && <button className="btn btn-small" onClick={clear}><Trash2 size={14} /> Clear chat</button>}
      </PageHeader>
      <ModeBadge status={status.data} />

      <div className="chat panel">
        <div className="chat-scroll">
          {messages.length === 0 && (
            <div className="chat-empty">
              <Bot size={36} />
              <h2>How can I help you learn today?</h2>
              <p className="muted">Try one of these:</p>
              <div className="chips wrap">
                {SUGGESTIONS.map((s) => <button key={s} className="chip" onClick={() => send(s)}>{s}</button>)}
              </div>
            </div>
          )}
          {messages.map((m, i) => <Message key={i} message={m} />)}
          {busy && <div className="msg bot"><div className="avatar"><Bot size={16} /></div><div className="bubble"><Loader2 className="spin" size={16} /> Thinking...</div></div>}
          <div ref={endRef} />
        </div>
        {error && <div className="form-error">{error}</div>}
        <form className="chat-input" onSubmit={(e) => { e.preventDefault(); send(text); }}>
          <input value={text} onChange={(e) => setText(e.target.value)} placeholder="Ask about a topic, a study plan or your next lesson..." maxLength={1000} aria-label="Message the AI Mentor" />
          <button className="btn btn-primary" disabled={busy || !text.trim()} aria-label="Send"><Send size={16} /></button>
        </form>
      </div>
    </div>
  );
}
