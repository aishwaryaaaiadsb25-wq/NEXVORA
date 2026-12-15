const API_BASE_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
const TOKEN_KEY = "nexvora_token";

let unauthorizedHandler = () => {};

export function onUnauthorized(handler) {
  unauthorizedHandler = handler;
}

export function getToken() {
  try {
    return localStorage.getItem(TOKEN_KEY);
  } catch {
    return null;
  }
}

export function setToken(token) {
  try {
    if (token) localStorage.setItem(TOKEN_KEY, token);
    else localStorage.removeItem(TOKEN_KEY);
  } catch {
    /* storage unavailable: session lasts until refresh */
  }
}

async function request(path, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  const token = getToken();
  if (token) headers.Authorization = `Bearer ${token}`;

  let response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new Error("Cannot reach the NEXVORA server. Start the backend (START_BACKEND) and try again.");
  }

  const isJson = (response.headers.get("content-type") || "").includes("application/json");
  const data = isJson ? await response.json() : await response.text();

  if (!response.ok) {
    let message = `Request failed (${response.status})`;
    if (data && typeof data === "object" && data.detail) {
      message = Array.isArray(data.detail)
        ? data.detail.map((item) => item.msg).join(". ")
        : data.detail;
    }
    if (response.status === 401 && token) unauthorizedHandler();
    throw new Error(message);
  }
  return data;
}

export const api = {
  register: (username, password, display_name) =>
    request("/api/auth/register", { method: "POST", body: { username, password, display_name } }),
  login: (username, password) =>
    request("/api/auth/login", { method: "POST", body: { username, password } }),
  logout: () => request("/api/auth/logout", { method: "POST" }),
  me: () => request("/api/auth/me"),

  dashboard: () => request("/api/dashboard"),
  courses: () => request("/api/courses"),
  course: (id) => request(`/api/courses/${encodeURIComponent(id)}`),
  lesson: (id) => request(`/api/lessons/${encodeURIComponent(id)}`),
  submitLessonQuiz: (id, answers) =>
    request(`/api/lessons/${encodeURIComponent(id)}/quiz`, { method: "POST", body: { answers } }),

  startFinal: (courseId) => request(`/api/courses/${encodeURIComponent(courseId)}/final`),
  submitFinal: (courseId, answers) =>
    request(`/api/courses/${encodeURIComponent(courseId)}/final`, { method: "POST", body: { answers } }),
  certificate: (courseId) => request(`/api/courses/${encodeURIComponent(courseId)}/certificate`),

  startBattle: (count) => request(`/api/boss-battle/start?count=${count}`),
  submitBattle: (token, answers) =>
    request("/api/boss-battle/submit", { method: "POST", body: { token, answers } }),
  battleHistory: () => request("/api/boss-battle/history"),

  achievements: () => request("/api/achievements"),
  progress: () => request("/api/progress"),

  mentorStatus: () => request("/api/mentor/status"),
  mentorHistory: () => request("/api/mentor/history"),
  mentorChat: (message) => request("/api/mentor/chat", { method: "POST", body: { message } }),
  mentorClear: () => request("/api/mentor/history", { method: "DELETE" }),
};
