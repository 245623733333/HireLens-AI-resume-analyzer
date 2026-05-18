const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export type AuthUser = {
  id: number;
  email: string;
  full_name: string;
  created_at: string;
};

export type AuthResponse = {
  access_token: string;
  token_type: string;
  user: AuthUser;
};

export type Analysis = {
  id: number;
  resume_filename: string;
  target_role: string;
  score: number;
  matched_skills: string[];
  missing_skills: string[];
  suggestions: string[];
  interview_questions: string[];
  feedback: string;
  created_at: string;
};

export type AnalysisListItem = Pick<Analysis, "id" | "resume_filename" | "target_role" | "score" | "missing_skills" | "created_at">;

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, options);
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(data.detail || "Request failed.");
  }
  return data as T;
}

function authHeaders(token: string) {
  return { Authorization: `Bearer ${token}` };
}

export const api = {
  signup(payload: { email: string; password: string; full_name: string }) {
    return request<AuthResponse>("/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  },
  login(payload: { email: string; password: string }) {
    return request<AuthResponse>("/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  },
  listAnalyses(token: string) {
    return request<AnalysisListItem[]>("/analyses", { headers: authHeaders(token) });
  },
  getAnalysis(token: string, id: number) {
    return request<Analysis>(`/analyses/${id}`, { headers: authHeaders(token) });
  },
  createAnalysis(token: string, form: FormData) {
    return request<Analysis>("/analyses", {
      method: "POST",
      headers: authHeaders(token),
      body: form,
    });
  },
  reportUrl(id: number, token: string) {
    return `${API_BASE_URL}/analyses/${id}/report?access_token=${encodeURIComponent(token)}`;
  },
};
