import { FormEvent, useEffect, useMemo, useState } from "react";
import {
  AlertCircle,
  ArrowDownToLine,
  BriefcaseBusiness,
  CheckCircle2,
  FileText,
  History,
  Loader2,
  LogOut,
  Sparkles,
  Target,
  UploadCloud,
} from "lucide-react";
import { api, type Analysis, type AnalysisListItem, type AuthUser } from "../lib/api";

type Mode = "login" | "signup";

export function App() {
  const [token, setToken] = useState(() => localStorage.getItem("hirelens_token") || "");
  const [user, setUser] = useState<AuthUser | null>(() => {
    const saved = localStorage.getItem("hirelens_user");
    return saved ? JSON.parse(saved) : null;
  });
  const [mode, setMode] = useState<Mode>("signup");
  const [authError, setAuthError] = useState("");
  const [busyAuth, setBusyAuth] = useState(false);
  const [history, setHistory] = useState<AnalysisListItem[]>([]);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [analysisError, setAnalysisError] = useState("");
  const [busyAnalysis, setBusyAnalysis] = useState(false);

  const averageScore = useMemo(() => {
    if (!history.length) return analysis?.score ?? 0;
    return Math.round(history.reduce((sum, item) => sum + item.score, 0) / history.length);
  }, [analysis?.score, history]);

  useEffect(() => {
    if (!token) return;
    api.listAnalyses(token).then(setHistory).catch(() => {
      localStorage.removeItem("hirelens_token");
      localStorage.removeItem("hirelens_user");
      setToken("");
      setUser(null);
    });
  }, [token]);

  async function handleAuth(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusyAuth(true);
    setAuthError("");
    const form = new FormData(event.currentTarget);
    try {
      const payload = {
        email: String(form.get("email")),
        password: String(form.get("password")),
        full_name: String(form.get("full_name") || "Candidate"),
      };
      const response = mode === "signup" ? await api.signup(payload) : await api.login(payload);
      setToken(response.access_token);
      setUser(response.user);
      localStorage.setItem("hirelens_token", response.access_token);
      localStorage.setItem("hirelens_user", JSON.stringify(response.user));
      setHistory(await api.listAnalyses(response.access_token));
    } catch (error) {
      setAuthError(error instanceof Error ? error.message : "Authentication failed.");
    } finally {
      setBusyAuth(false);
    }
  }

  async function handleAnalyze(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!token) return;
    setBusyAnalysis(true);
    setAnalysisError("");
    const form = new FormData(event.currentTarget);
    try {
      const result = await api.createAnalysis(token, form);
      setAnalysis(result);
      setHistory(await api.listAnalyses(token));
    } catch (error) {
      setAnalysisError(error instanceof Error ? error.message : "Analysis failed.");
    } finally {
      setBusyAnalysis(false);
    }
  }

  async function openHistoryItem(id: number) {
    if (!token) return;
    setAnalysis(await api.getAnalysis(token, id));
  }

  function logout() {
    localStorage.removeItem("hirelens_token");
    localStorage.removeItem("hirelens_user");
    setToken("");
    setUser(null);
    setAnalysis(null);
    setHistory([]);
  }

  if (!token || !user) {
    return (
      <main className="min-h-screen bg-slate-950 text-white">
        <section className="mx-auto grid min-h-screen max-w-6xl items-center gap-10 px-6 py-10 lg:grid-cols-[1.1fr_0.9fr]">
          <div>
            <div className="mb-6 inline-flex items-center gap-2 border border-cyan-300/30 bg-cyan-300/10 px-3 py-2 text-sm text-cyan-100">
              <Sparkles size={16} />
              AI resume intelligence for interview prep
            </div>
            <h1 className="max-w-3xl text-5xl font-semibold leading-tight text-white md:text-6xl">
              HireLens AI
            </h1>
            <p className="mt-5 max-w-2xl text-lg leading-8 text-slate-300">
              Upload a resume, paste a job description, and get an ATS score, missing skills,
              tailored project ideas, interview questions, and a downloadable report.
            </p>
            <div className="mt-8 grid gap-4 sm:grid-cols-3">
              {["FastAPI backend", "React dashboard", "LLM-ready workflow"].map((item) => (
                <div key={item} className="border border-white/10 bg-white/5 p-4 text-sm text-slate-200">
                  <CheckCircle2 className="mb-3 text-emerald-300" size={20} />
                  {item}
                </div>
              ))}
            </div>
          </div>

          <form onSubmit={handleAuth} className="border border-white/10 bg-white p-6 text-slate-950 shadow-2xl">
            <div className="mb-6 flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-cyan-700">Welcome</p>
                <h2 className="text-2xl font-semibold">{mode === "signup" ? "Create account" : "Sign in"}</h2>
              </div>
              <button
                type="button"
                className="border border-slate-300 px-3 py-2 text-sm font-medium"
                onClick={() => setMode(mode === "signup" ? "login" : "signup")}
              >
                {mode === "signup" ? "Login" : "Signup"}
              </button>
            </div>
            {mode === "signup" && (
              <label className="field-label">
                Full name
                <input name="full_name" required minLength={2} className="text-field" placeholder="Sriram Kumar" />
              </label>
            )}
            <label className="field-label">
              Email
              <input name="email" type="email" required className="text-field" placeholder="you@example.com" />
            </label>
            <label className="field-label">
              Password
              <input name="password" type="password" required minLength={8} className="text-field" placeholder="At least 8 characters" />
            </label>
            {authError && <ErrorMessage message={authError} />}
            <button className="mt-5 flex w-full items-center justify-center gap-2 bg-slate-950 px-4 py-3 font-semibold text-white" disabled={busyAuth}>
              {busyAuth && <Loader2 className="animate-spin" size={18} />}
              {mode === "signup" ? "Create account" : "Sign in"}
            </button>
          </form>
        </section>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-100 text-slate-950">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="grid h-10 w-10 place-items-center bg-slate-950 text-white">
              <Target size={20} />
            </div>
            <div>
              <h1 className="text-xl font-semibold">HireLens AI</h1>
              <p className="text-sm text-slate-500">Signed in as {user.full_name}</p>
            </div>
          </div>
          <button onClick={logout} className="icon-button" title="Log out">
            <LogOut size={18} />
          </button>
        </div>
      </header>

      <section className="mx-auto grid max-w-7xl gap-6 px-6 py-6 lg:grid-cols-[360px_1fr]">
        <aside className="space-y-6">
          <div className="panel">
            <div className="mb-5 flex items-center gap-3">
              <UploadCloud className="text-cyan-700" />
              <h2 className="text-lg font-semibold">New analysis</h2>
            </div>
            <form onSubmit={handleAnalyze} className="space-y-4">
              <label className="field-label">
                Target role
                <input name="target_role" className="text-field" defaultValue="Software Engineer" />
              </label>
              <label className="field-label">
                Resume PDF
                <input name="resume" type="file" accept="application/pdf" required className="file-field" />
              </label>
              <label className="field-label">
                Job description
                <textarea
                  name="job_description"
                  required
                  minLength={80}
                  className="text-field min-h-44 resize-y"
                  placeholder="Paste the full job description here..."
                />
              </label>
              {analysisError && <ErrorMessage message={analysisError} />}
              <button className="flex w-full items-center justify-center gap-2 bg-cyan-700 px-4 py-3 font-semibold text-white" disabled={busyAnalysis}>
                {busyAnalysis ? <Loader2 className="animate-spin" size={18} /> : <Sparkles size={18} />}
                Analyze resume
              </button>
            </form>
          </div>

          <div className="panel">
            <div className="mb-4 flex items-center justify-between">
              <div className="flex items-center gap-2">
                <History size={18} />
                <h2 className="font-semibold">Previous analyses</h2>
              </div>
              <span className="text-sm text-slate-500">{history.length}</span>
            </div>
            <div className="space-y-2">
              {history.length === 0 && <p className="text-sm text-slate-500">Your completed reports will appear here.</p>}
              {history.map((item) => (
                <button key={item.id} onClick={() => openHistoryItem(item.id)} className="history-row">
                  <span className="truncate font-medium">{item.target_role}</span>
                  <span className="score-pill">{item.score}</span>
                </button>
              ))}
            </div>
          </div>
        </aside>

        <section className="space-y-6">
          <div className="grid gap-4 md:grid-cols-3">
            <Metric icon={<Target size={19} />} label="Latest score" value={analysis ? `${analysis.score}/100` : "Waiting"} />
            <Metric icon={<BriefcaseBusiness size={19} />} label="Reports" value={String(history.length)} />
            <Metric icon={<FileText size={19} />} label="Average score" value={averageScore ? `${averageScore}/100` : "N/A"} />
          </div>

          {analysis ? (
            <AnalysisView analysis={analysis} token={token} />
          ) : (
            <div className="empty-state">
              <FileText size={48} className="text-cyan-700" />
              <h2 className="text-2xl font-semibold">Upload a resume to begin</h2>
              <p className="max-w-xl text-center text-slate-600">
                The report will show ATS match score, matched skills, missing skills,
                project suggestions, interview questions, and recruiter-ready feedback.
              </p>
            </div>
          )}
        </section>
      </section>
    </main>
  );
}

function ErrorMessage({ message }: { message: string }) {
  return (
    <div className="flex items-start gap-2 border border-red-200 bg-red-50 p-3 text-sm text-red-700">
      <AlertCircle size={17} />
      <span>{message}</span>
    </div>
  );
}

function Metric({ icon, label, value }: { icon: JSX.Element; label: string; value: string }) {
  return (
    <div className="panel flex items-center gap-4">
      <div className="grid h-11 w-11 place-items-center bg-cyan-50 text-cyan-800">{icon}</div>
      <div>
        <p className="text-sm text-slate-500">{label}</p>
        <p className="text-2xl font-semibold">{value}</p>
      </div>
    </div>
  );
}

function AnalysisView({ analysis, token }: { analysis: Analysis; token: string }) {
  return (
    <div className="panel">
      <div className="mb-6 flex flex-col justify-between gap-4 border-b border-slate-200 pb-5 md:flex-row md:items-center">
        <div>
          <p className="text-sm font-medium text-cyan-700">{analysis.resume_filename}</p>
          <h2 className="text-3xl font-semibold">{analysis.target_role}</h2>
        </div>
        <a className="flex items-center justify-center gap-2 bg-slate-950 px-4 py-3 font-semibold text-white" href={api.reportUrl(analysis.id, token)}>
          <ArrowDownToLine size={18} />
          Download report
        </a>
      </div>

      <div className="mb-6 grid gap-4 md:grid-cols-[180px_1fr]">
        <div className="grid place-items-center bg-slate-950 p-6 text-white">
          <span className="text-5xl font-semibold">{analysis.score}</span>
          <span className="text-sm text-slate-300">ATS score</span>
        </div>
        <p className="border border-slate-200 bg-slate-50 p-5 leading-7 text-slate-700">{analysis.feedback}</p>
      </div>

      <div className="grid gap-5 xl:grid-cols-2">
        <ListBlock title="Matched skills" items={analysis.matched_skills} positive />
        <ListBlock title="Missing skills" items={analysis.missing_skills} />
        <ListBlock title="Project improvements" items={analysis.suggestions} wide />
        <ListBlock title="Interview questions" items={analysis.interview_questions} wide />
      </div>
    </div>
  );
}

function ListBlock({ title, items, positive = false, wide = false }: { title: string; items: string[]; positive?: boolean; wide?: boolean }) {
  return (
    <section className={wide ? "xl:col-span-2" : ""}>
      <h3 className="mb-3 font-semibold">{title}</h3>
      <div className="flex flex-wrap gap-2">
        {items.length === 0 && <span className="text-sm text-slate-500">Nothing detected yet.</span>}
        {items.map((item) => (
          <span key={item} className={positive ? "tag tag-good" : "tag"}>
            {item}
          </span>
        ))}
      </div>
    </section>
  );
}
