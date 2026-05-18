import os
import tempfile

from fastapi.testclient import TestClient

db_path = os.path.join(tempfile.gettempdir(), "hirelens-test.db")
os.environ["DATABASE_URL"] = f"sqlite:///{db_path}"

from app.main import app


def test_health() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


def test_signup_login_and_history() -> None:
    with TestClient(app) as client:
        email = "candidate-test@example.com"
        signup = client.post(
            "/auth/signup",
            json={"email": email, "full_name": "Candidate Test", "password": "password123"},
        )
        if signup.status_code == 409:
            login = client.post("/auth/login", json={"email": email, "password": "password123"})
            assert login.status_code == 200
            token = login.json()["access_token"]
        else:
            assert signup.status_code == 201
            token = signup.json()["access_token"]

        history = client.get("/analyses", headers={"Authorization": f"Bearer {token}"})
        assert history.status_code == 200
        assert isinstance(history.json(), list)
