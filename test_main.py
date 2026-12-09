import hashlib

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_welcome_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the API! Customized for Anubha Saxena"
    }


def test_generate_checksum():
    text = "hello"
    response = client.post("/generate/", json={"text": text})

    assert response.status_code == 200
    assert response.json() == {
        "checksum": hashlib.md5(text.encode()).hexdigest()
    }


def test_generate_missing_text_field():
    response = client.post("/generate/", json={})

    assert response.status_code == 422


def test_generate_empty_text():
    response = client.post("/generate/", json={"text": ""})

    assert response.status_code == 200
    assert response.json() == {
        "checksum": hashlib.md5(b"").hexdigest()
    }
