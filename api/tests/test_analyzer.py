from app.services.analyzer import analyze_resume


def test_generic_fullstack_internship_matches_real_resume_skills() -> None:
    resume = """
    Computer Science student with React.js, FastAPI, Node.js, MongoDB, SQLAlchemy, SQLite,
    JWT Authentication, REST APIs, HTML, CSS, JavaScript, Git, GitHub, Agile and Scrum.
    Built full-stack backend and frontend applications with role-based access control.
    """
    job = """
    Develop user-facing features using modern front-end technologies. Build robust back-end
    services and APIs. Design and manage databases. Write clean, maintainable, documented code.
    Perform testing and debugging. Participate in code reviews. Assist in deployment and
    maintenance of full-stack applications.
    """

    result = analyze_resume(resume, job, "fullstack intern")

    assert result["score"] >= 50
    assert "frontend" in result["matched_skills"]
    assert "backend" in result["matched_skills"]
    assert "rest api" in result["matched_skills"]
    assert "applications." not in result["missing_skills"]
