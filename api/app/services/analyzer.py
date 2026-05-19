from __future__ import annotations

import json
import re


SKILL_LIBRARY = {
    "python", "fastapi", "django", "flask", "javascript", "typescript", "react", "redux", "tailwind",
    "html", "css", "node.js", "express", "postgresql", "mysql", "mongodb", "sqlite", "sqlalchemy",
    "pydantic", "redis", "docker", "kubernetes", "aws", "azure", "gcp", "ci/cd", "github actions",
    "git", "github", "linux", "rest api", "api design", "graphql", "jwt", "oauth", "sql", "nosql",
    "frontend", "backend", "full-stack", "database design", "deployment", "debugging", "testing",
    "clean code", "documentation", "code review", "agile", "scrum", "machine learning",
    "deep learning", "computer vision", "nlp", "llm", "rag", "embeddings", "vector search",
    "pandas", "numpy", "scikit-learn", "pytorch", "tensorflow", "pytest", "unit testing",
    "microservices", "system design", "data structures", "algorithms",
}

SKILL_ALIASES = {
    "front end": "frontend",
    "front-end": "frontend",
    "frontend development": "frontend",
    "user-facing": "frontend",
    "ui": "frontend",
    "back end": "backend",
    "back-end": "backend",
    "backend development": "backend",
    "server-side": "backend",
    "full stack": "full-stack",
    "full-stack development": "full-stack",
    "apis": "rest api",
    "api": "rest api",
    "rest": "rest api",
    "services": "backend",
    "databases": "database design",
    "data storage": "database design",
    "data retrieval": "database design",
    "dbms": "database design",
    "deploy": "deployment",
    "deployed": "deployment",
    "maintenance": "deployment",
    "debug": "debugging",
    "well-documented": "documentation",
    "well documented": "documentation",
    "maintainable": "clean code",
    "team environment": "agile",
    "collaborative": "agile",
    "reviews": "code review",
    "react.js": "react",
    "nodejs": "node.js",
    "node": "node.js",
    "jwt authentication": "jwt",
    "role-based access control": "jwt",
    "pymongo": "mongodb",
    "motor": "mongodb",
    "vite": "react",
}

STOPWORDS = {
    "and", "the", "with", "for", "from", "that", "this", "will", "your", "you", "are", "our",
    "have", "has", "using", "use", "into", "build", "work", "team", "role", "experience",
    "develop", "implement", "maintain", "design", "manage", "collaborate", "write", "perform",
    "participate", "stay", "assist", "troubleshoot", "resolve", "candidates", "should",
    "possess", "strong", "understanding", "common", "expected", "ability", "effectively",
}


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z+#-]{1,}", normalize_text(text))


def normalize_text(text: str) -> str:
    normalized = text.lower()
    normalized = normalized.replace("react.js", "react")
    normalized = normalized.replace("node.js", "nodejs")
    normalized = normalized.replace("fullstack", "full stack")
    normalized = re.sub(r"[/_]", " ", normalized)
    normalized = re.sub(r"[^\w+#.-]+", " ", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def _contains_skill(text: str, skill: str) -> bool:
    normalized = normalize_text(text)
    normalized_skill = normalize_text(skill)
    return re.search(rf"(?<!\w){re.escape(normalized_skill)}(?!\w)", normalized) is not None


def extract_skills(text: str) -> list[str]:
    normalized = normalize_text(text)
    found = {skill for skill in SKILL_LIBRARY if _contains_skill(normalized, skill)}
    for phrase, skill in SKILL_ALIASES.items():
        if _contains_skill(normalized, phrase):
            found.add(skill)

    # Generic internship descriptions often say "front-end technologies" instead of
    # naming React/TypeScript. Infer expected capabilities without inventing nonsense tokens.
    if "frontend" in found:
        found.update({"javascript", "react", "html", "css"})
    if "backend" in found:
        found.update({"rest api"})
    if "full-stack" in found:
        found.update({"frontend", "backend", "javascript", "react", "rest api", "database design"})
    if "database design" in found:
        found.add("sql")
    if "testing" in found:
        found.add("debugging")
    return sorted(found)


def analyze_resume(resume_text: str, job_description: str, target_role: str) -> dict:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    resume_words = set(_tokens(resume_text))
    jd_words = {token for token in _tokens(job_description) if token not in STOPWORDS}
    keyword_overlap = len(resume_words & jd_words) / max(len(jd_words), 1)
    skill_overlap = len(matched) / max(len(job_skills), 1)
    score = round((skill_overlap * 70) + (keyword_overlap * 30))
    score = max(5, min(98, score))

    suggestions = build_suggestions(missing, target_role)
    questions = build_interview_questions(matched, missing, target_role)
    feedback = build_feedback(score, matched, missing, target_role)

    return {
        "score": score,
        "matched_skills": matched[:20],
        "missing_skills": missing[:20],
        "suggestions": suggestions,
        "interview_questions": questions,
        "feedback": feedback,
    }


def build_suggestions(missing: list[str], target_role: str) -> list[str]:
    priority = missing[:5]
    if not priority:
        return [
            f"Add measurable impact bullets tailored to the {target_role} description.",
            "Include architecture, scale, latency, cost, or reliability metrics where possible.",
            "Create a short project summary section that mirrors the job's most important keywords.",
        ]
    skill_bullets = [f"Add resume bullets showing hands-on experience with {skill}." for skill in priority[:2]]
    return [
        f"Build a focused project using {', '.join(priority[:3])} and describe the business problem, architecture, and outcome.",
        *skill_bullets,
        "Quantify scope: users, requests, dataset size, latency, accuracy, or deployment impact.",
        "Mirror important job-description phrases naturally in your skills and project sections.",
    ]


def build_interview_questions(matched: list[str], missing: list[str], target_role: str) -> list[str]:
    questions = [
        f"Walk me through a project that proves you are ready for a {target_role} role.",
        "How would you design this platform so resume analysis jobs are reliable and observable?",
        "How do you validate that an AI-generated recommendation is useful and not misleading?",
    ]
    for skill in matched[:3]:
        questions.append(f"Explain a production tradeoff you made while using {skill}.")
    for skill in missing[:3]:
        questions.append(f"If a project required {skill}, how would you learn it and deliver safely?")
    return questions[:8]


def build_feedback(score: int, matched: list[str], missing: list[str], target_role: str) -> str:
    if score >= 80:
        level = "strong match"
    elif score >= 55:
        level = "promising match"
    else:
        level = "early match"

    matched_text = ", ".join(matched[:6]) or "general software experience"
    missing_text = ", ".join(missing[:5]) or "more measurable role-specific proof"
    return (
        f"This resume is a {level} for {target_role}. It already signals {matched_text}. "
        f"The fastest improvement is to add credible evidence for {missing_text} and convert generic bullets into outcomes."
    )


def dumps(value: list[str]) -> str:
    return json.dumps(value, ensure_ascii=True)


def loads(value: str) -> list[str]:
    return json.loads(value or "[]")
