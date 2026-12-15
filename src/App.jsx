import { Suspense, lazy, useEffect, useState, useSyncExternalStore } from "react";
import { Award, Bot, Home as HomeIcon, BookOpen, LogOut, Swords, TrendingUp, Loader2 } from "lucide-react";
import { api, getToken, onUnauthorized, setToken } from "./api.js";
import ToastProvider from "./components/Toast.jsx";
import Auth from "./components/Auth.jsx";
import Home from "./components/Home.jsx";
import { CourseDetail, CourseList } from "./components/Courses.jsx";
import Lesson from "./components/Lesson.jsx";
import FinalAssessment from "./components/FinalAssessment.jsx";
import Certificate from "./components/Certificate.jsx";
import AIMentor from "./components/AIMentor.jsx";
import BossBattle from "./components/BossBattle.jsx";
import Achievements from "./components/Achievements.jsx";
const Progress = lazy(() => import("./components/Progress.jsx")); // keeps the charting library out of the first load

// The final navigation contains only these six sections.
const NAV = [
  { path: "", label: "Home", Icon: HomeIcon },
  { path: "courses", label: "Courses", Icon: BookOpen },
  { path: "mentor", label: "AI Mentor", Icon: Bot },
  { path: "boss-battle", label: "Boss Battle", Icon: Swords },
  { path: "achievements", label: "Achievements", Icon: Award },
  { path: "progress", label: "My Progress", Icon: TrendingUp },
];

function subscribe(callback) {
  window.addEventListener("hashchange", callback);
  return () => window.removeEventListener("hashchange", callback);
}

function useRoute() {
  const hash = useSyncExternalStore(subscribe, () => window.location.hash);
  return hash.replace(/^#\/?/, "").split("?")[0].split("/").filter(Boolean).map(decodeURIComponent);
}

function Page({ route }) {
  const [section, a, b] = route;
  switch (section) {
    case "courses":
      if (!a) return <CourseList />;
      if (b === "final") return <FinalAssessment key={a} courseId={a} />;
      if (b === "certificate") return <Certificate key={a} courseId={a} />;
      if (b) return <Lesson key={b} courseId={a} lessonId={b} />;
      return <CourseDetail key={a} courseId={a} />;
    case "mentor":
      return <AIMentor />;
    case "boss-battle":
      return <BossBattle />;
    case "achievements":
      return <Achievements />;
    case "progress":
      return <Suspense fallback={<div className="center-note"><Loader2 className="spin" size={22} /> Loading...</div>}><Progress /></Suspense>;
    default:
      return <Home />;
  }
}

function Shell({ user, onLogout }) {
  const route = useRoute();
  const section = route[0] || "";

  useEffect(() => {
    window.scrollTo({ top: 0 });
  }, [route.join("/")]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className="app">
      <header className="topbar no-print">
        <a className="brand" href="#/"><span className="brand-mark">N</span> NEXVORA</a>
        <nav className="nav" aria-label="Main navigation">
          {NAV.map(({ path, label, Icon }) => (
            <a key={path} href={`#/${path}`} className={section === path ? "active" : ""} aria-current={section === path ? "page" : undefined}>
              <Icon size={17} /> <span>{label}</span>
            </a>
          ))}
        </nav>
        <div className="user-box">
          <span className="user-name" title={user.username}>{user.display_name}</span>
          <button className="icon-btn" onClick={onLogout} aria-label="Log out" title="Log out"><LogOut size={17} /></button>
        </div>
      </header>
      <main className="content" id="main">
        <Page route={route} />
      </main>
    </div>
  );
}

export default function App() {
  const [user, setUser] = useState(null);
  const [checking, setChecking] = useState(Boolean(getToken()));

  useEffect(() => {
    onUnauthorized(() => {
      setToken(null);
      setUser(null);
    });
    if (!getToken()) return;
    api.me()
      .then(setUser)
      .catch(() => setToken(null))
      .finally(() => setChecking(false));
  }, []);

  const logout = async () => {
    try {
      await api.logout();
    } catch {
      /* the server session may already be gone */
    }
    setToken(null);
    setUser(null);
    window.location.hash = "#/";
  };

  if (checking) return <div className="center-note full"><Loader2 className="spin" size={24} /> Loading NEXVORA...</div>;

  return (
    <ToastProvider>
      {user ? <Shell user={user} onLogout={logout} /> : <Auth onAuthenticated={setUser} />}
    </ToastProvider>
  );
}
