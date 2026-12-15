import { useRef, useState } from "react";
import { ChevronRight, Download, Lock, Printer } from "lucide-react";
import { api } from "../api.js";
import { useApi } from "../hooks.js";
import { Loading } from "./ui.jsx";

function longDate(iso) {
  const date = new Date(`${iso}T12:00:00`);
  return Number.isNaN(date.getTime()) ? iso : date.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
}

function fitFontSize(text, base, maxChars) {
  return text.length <= maxChars ? base : Math.max(26, Math.floor(base * (maxChars / text.length)));
}

function CertificateSvg({ cert, svgRef }) {
  const nameSize = fitFontSize(cert.student_name, 58, 20);
  const courseSize = fitFontSize(cert.course_name, 40, 26);
  return (
    <svg ref={svgRef} xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 700" className="certificate-svg" role="img" aria-label={`Certificate of completion for ${cert.student_name}`}>
      <defs>
        <linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#6366f1" /><stop offset="1" stopColor="#22d3ee" /></linearGradient>
      </defs>
      <rect width="1000" height="700" fill="#fffdf7" />
      <rect x="24" y="24" width="952" height="652" fill="none" stroke="url(#cg)" strokeWidth="10" />
      <rect x="44" y="44" width="912" height="612" fill="none" stroke="#c9a227" strokeWidth="2" />
      <text x="500" y="112" textAnchor="middle" fontFamily="Georgia, serif" fontSize="34" fontWeight="700" fill="#312e81" letterSpacing="8">NEXVORA</text>
      <text x="500" y="140" textAnchor="middle" fontFamily="Arial, sans-serif" fontSize="13" fill="#64748b" letterSpacing="4">LEARN. EXPLORE. BUILD. LEVEL UP.</text>
      <text x="500" y="215" textAnchor="middle" fontFamily="Georgia, serif" fontSize="48" fill="#1e1b4b">Certificate of Completion</text>
      <text x="500" y="268" textAnchor="middle" fontFamily="Arial, sans-serif" fontSize="18" fill="#475569">This is to certify that</text>
      <text x="500" y="340" textAnchor="middle" fontFamily="Georgia, serif" fontStyle="italic" fontSize={nameSize} fill="#4338ca">{cert.student_name}</text>
      <line x1="220" y1="360" x2="780" y2="360" stroke="#c9a227" strokeWidth="1.5" />
      <text x="500" y="406" textAnchor="middle" fontFamily="Arial, sans-serif" fontSize="18" fill="#475569">has successfully completed all {cert.lessons} lessons and passed the final assessment of</text>
      <text x="500" y="466" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize={courseSize} fill="#1e1b4b">{cert.course_name}</text>
      <text x="500" y="506" textAnchor="middle" fontFamily="Arial, sans-serif" fontSize="16" fill="#475569">{cert.final_score != null ? `Final assessment score: ${cert.final_score}%` : ""}</text>
      <g fontFamily="Arial, sans-serif" fill="#334155">
        <text x="170" y="590" fontSize="18" fontWeight="700">{longDate(cert.issued_date)}</text>
        <line x1="150" y1="598" x2="350" y2="598" stroke="#94a3b8" />
        <text x="170" y="620" fontSize="13" fill="#64748b">Date of completion</text>
        <text x="650" y="590" fontSize="20" fontFamily="Georgia, serif" fontStyle="italic" fill="#312e81">NEXVORA Learning Platform</text>
        <line x1="640" y1="598" x2="860" y2="598" stroke="#94a3b8" />
        <text x="650" y="620" fontSize="13" fill="#64748b">Authorised by</text>
      </g>
      <text x="500" y="636" textAnchor="middle" fontFamily="Arial, sans-serif" fontSize="12" fill="#94a3b8">Certificate ID: {cert.certificate_id}</text>
    </svg>
  );
}

export default function Certificate({ courseId }) {
  const { data: cert, error, loading, reload } = useApi(() => api.certificate(courseId), `cert-${courseId}`);
  const svgRef = useRef(null);
  const [downloadError, setDownloadError] = useState("");

  if (loading) return <Loading text="Loading certificate..." />;
  if (error) {
    return (
      <div className="stack">
        <nav className="breadcrumb"><a href="#/courses">Courses</a> <ChevronRight size={14} /> <a href={`#/courses/${courseId}`}>Course</a> <ChevronRight size={14} /> <span>Certificate</span></nav>
        <div className="panel locked-panel">
          <Lock size={32} />
          <h2>Certificate not available yet</h2>
          <p className="muted">{error.message}</p>
          <div className="row">
            <a className="btn btn-primary" href={`#/courses/${courseId}`}>Back to course</a>
            <button className="btn" onClick={reload}>Check again</button>
          </div>
        </div>
      </div>
    );
  }

  const downloadPng = () => {
    setDownloadError("");
    try {
      const svg = svgRef.current;
      const xml = new XMLSerializer().serializeToString(svg);
      const url = URL.createObjectURL(new Blob([xml], { type: "image/svg+xml;charset=utf-8" }));
      const image = new Image();
      image.onload = () => {
        const canvas = document.createElement("canvas");
        canvas.width = 2000;
        canvas.height = 1400;
        canvas.getContext("2d").drawImage(image, 0, 0, 2000, 1400);
        URL.revokeObjectURL(url);
        canvas.toBlob((blob) => {
          const link = document.createElement("a");
          link.href = URL.createObjectURL(blob);
          link.download = `NEXVORA-certificate-${cert.certificate_id}.png`;
          link.click();
          setTimeout(() => URL.revokeObjectURL(link.href), 1000);
        }, "image/png");
      };
      image.onerror = () => setDownloadError("Could not create the image. Use Print / Save as PDF instead.");
      image.src = url;
    } catch {
      setDownloadError("Could not create the image. Use Print / Save as PDF instead.");
    }
  };

  return (
    <div className="stack certificate-page">
      <nav className="breadcrumb no-print"><a href="#/courses">Courses</a> <ChevronRight size={14} /> <a href={`#/courses/${courseId}`}>{cert.course_name}</a> <ChevronRight size={14} /> <span>Certificate</span></nav>
      <div className="page-header no-print">
        <div>
          <h1>Your certificate</h1>
          <p className="muted">Congratulations, {cert.student_name}! Print it, save it as a PDF or download it as an image.</p>
        </div>
        <div className="row">
          <button className="btn btn-primary" onClick={() => window.print()}><Printer size={16} /> Print / Save as PDF</button>
          <button className="btn" onClick={downloadPng}><Download size={16} /> Download PNG</button>
        </div>
      </div>
      {downloadError && <div className="form-error no-print">{downloadError}</div>}
      <div className="certificate-wrap"><CertificateSvg cert={cert} svgRef={svgRef} /></div>
    </div>
  );
}
