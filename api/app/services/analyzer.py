from __future__ import annotations

import json
import re
from collections import Counter


SKILL_LIBRARY = {
    "python", "fastapi", "django", "flask", "javascript", "typescript", "react", "redux", "tailwind",
    "node.js", "express", "postgresql", "mysql", "mongodb", "redis", "docker", "kubernetes",
    "aws", "azure", "gcp", "ci/cd", "github actions", "linux", "rest api", "graphql", "jwt",
    "oauth", "sql", "nosql", "machine learning", "deep learning", "nlp", "llm", "rag",
    "embeddings", "vector search", "pandas", "numpy", "scikit-learn", "pytorch", "tensorflow",
    "pytest", "unit testing", "microservices", "system design", "data structures", "algorithms",
}

STOPWORDS = {
    "and", "the", "with", "for", "from", "that", "this", "will", "your", "you", "are", "our",
    "have", "has", "using", "use", "into", "build", "work", "team", "role", "experience",
}


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z+#./-]{1,}", text.lower())


def _contains_skill(text: str, skill: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(skill)}(?!\w)", text.lower()) is not None


def extract_skills(text: str) -> list[str]:
    found = {skill for skill in SKILL_LIBRARY if _contains_skill(text, skill)}
    common_terms = Counter(token for token in _tokens(text) if token not in STOPWORDS)
    for term, count in common_terms.most_common(18):
        if count >= 2 and len(term) > 3:
            found.add(term)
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
