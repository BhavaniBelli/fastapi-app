from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_signup_and_login():
    response = client.post("/signup", json={"username": "testuser", "password": "1234"})
    assert response.status_code == 200

    response = client.post("/token", data={"username": "testuser", "password": "1234"})
    assert response.status_code == 200
    token = response.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/tasks/", json={"title": "Task 1", "description": "Do it"}, headers=headers)
    assert response.status_code == 200

    response = client.get("/tasks/", headers=headers)
    assert response.status_code == 200
