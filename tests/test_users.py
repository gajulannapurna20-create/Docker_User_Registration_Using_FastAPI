"""Automated API tests. Run: docker compose exec app python -m pytest -v tests/test_users.py"""
import uuid

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def new_user(**overrides):
    """Build a valid user with a unique email so tests never clash."""
    data = {
        "first_name": "Test",
        "last_name": "User",
        "email": f"test_{uuid.uuid4().hex[:8]}@example.com",
        "phone": "9999999999",
        "city": "Pune",
        "password": "secret123",
    }
    data.update(overrides)
    return data


def test_register_and_list_users():
    payload = new_user()
    r = client.post("/users/register", json=payload)
    assert r.status_code == 201
    body = r.json()
    assert body["email"] == payload["email"]
    assert "password" not in body and "password_hash" not in body

    r = client.get("/users")
    assert r.status_code == 200
    assert any(u["id"] == body["id"] for u in r.json())


def test_duplicate_email():
    payload = new_user()
    assert client.post("/users/register", json=payload).status_code == 201
    r = client.post("/users/register", json=payload)
    assert r.status_code == 400
    assert r.json()["detail"] == "Email already registered"


def test_invalid_email_and_short_password():
    assert client.post("/users/register", json=new_user(email="not-an-email")).status_code == 422
    assert client.post("/users/register", json=new_user(password="123")).status_code == 422


def test_get_update_delete_user():
    user_id = client.post("/users/register", json=new_user()).json()["id"]

    r = client.get(f"/users/{user_id}")
    assert r.status_code == 200

    r = client.put(f"/users/{user_id}", json={"city": "Mumbai"})
    assert r.status_code == 200
    assert r.json()["city"] == "Mumbai"

    assert client.delete(f"/users/{user_id}").status_code == 200
    assert client.get(f"/users/{user_id}").status_code == 404


def test_missing_user():
    assert client.get("/users/999999").status_code == 404
    assert client.put("/users/999999", json={"city": "X"}).status_code == 404
    assert client.delete("/users/999999").status_code == 404
