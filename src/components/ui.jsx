import { useState } from "react";
import { AlertTriangle, Check, Copy, Loader2 } from "lucide-react";
import { ICONS } from "../icons.js";

export function Icon({ name, size = 20, ...props }) {
  const Component = ICONS[name] || ICONS["book-open"];
  return <Component size={size} {...props} />;
}

export function ProgressBar({ value, color, label }) {
  const pct = Math.max(0, Math.min(100, Number(value) || 0));
  return (
    <div className="progress" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100} aria-label={label}>
      <div className="progress-fill" style={{ width: `${pct}%`, background: color || undefined }} />
    </div>
  );
}

export function Loading({ text = "Loading..." }) {
  return (
    <div className="center-note"><Loader2 className="spin" size={22} /> {text}</div>
  );
}

export function ErrorBox({ error, onRetry }) {
  return (
    <div className="error-box" role="alert">
      <AlertTriangle size={20} />
      <div>
        <strong>Something went wrong</strong>
        <p>{error?.message || String(error)}</p>
        {onRetry && <button className="btn btn-small" onClick={onRetry}>Try again</button>}
      </div>
    </div>
  );
}

/** Splits text on `code` and **bold** markers. Safe: never uses innerHTML. */
function Inline({ text }) {
  const parts = text.split(/(`[^`]+`|\*\*[^*]+\*\*)/g);
  return parts.map((part, i) => {
    if (part.startsWith("`") && part.endsWith("`") && part.length > 2) return <code key={i}>{part.slice(1, -1)}</code>;
    if (part.startsWith("**") && part.endsWith("**") && part.length > 4) return <strong key={i}>{part.slice(2, -2)}</strong>;
    return part;
  });
}

/** Paragraphs separated by blank lines; lines starting with "- " become bullet lists. */
export function RichText({ text }) {
  const blocks = String(text || "").trim().split(/\n{2,}/);
  return (
    <div className="rich">
      {blocks.map((block, i) => {
        const lines = block.split("\n");
        const bullets = lines.filter((l) => /^\s*[-*] /.test(l));
        if (bullets.length === lines.length) {
          return <ul key={i}>{lines.map((l, j) => <li key={j}><Inline text={l.replace(/^\s*[-*] /, "")} /></li>)}</ul>;
        }
        return <p key={i}>{lines.map((l, j) => <span key={j}>{j > 0 && <br />}<Inline text={l} /></span>)}</p>;
      })}
    </div>
  );
}

export function CodeBlock({ code, language }) {
  const [copied, setCopied] = useState(false);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(code);
      setCopied(true);
      setTimeout(() => setCopied(false), 1600);
    } catch {
      /* clipboard unavailable */
    }
  };
  return (
    <div className="codeblock">
      <div className="codeblock-bar">
        <span>{language || "code"}</span>
        <button className="icon-btn" onClick={copy} aria-label="Copy code">
          {copied ? <Check size={15} /> : <Copy size={15} />} {copied ? "Copied" : "Copy"}
        </button>
      </div>
      <pre><code>{code}</code></pre>
    </div>
  );
}

export function PageHeader({ title, subtitle, children }) {
  return (
    <div className="page-header">
      <div>
        <h1>{title}</h1>
        {subtitle && <p className="muted">{subtitle}</p>}
      </div>
      {children}
    </div>
  );
}

export function StatCard({ icon, label, value, hint, tone }) {
  return (
    <div className={`stat-card ${tone ? `tone-${tone}` : ""}`}>
      <div className="stat-icon"><Icon name={icon} size={20} /></div>
      <div>
        <div className="stat-value">{value}</div>
        <div className="stat-label">{label}</div>
        {hint && <div className="stat-hint">{hint}</div>}
      </div>
    </div>
  );
}
