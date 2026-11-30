from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_chat_with_valid_question():

    response = client.post(
        "/chat",
        json={
            "question": "Explain how transformers work"
        }
    )

    assert response.status_code == 200

    assert response.json() == {
        "question": "Explain how transformers work",
        "answer": "This is a placeholder answer from our Personal Knowledge Agent.",
        "status": "success"
    }


def test_chat_with_short_question():

    response = client.post(
        "/chat",
        json={
            "question": "Hi"
        }
    )

    assert response.status_code == 422


def test_chat_with_missing_question():

    response = client.post(
        "/chat",
        json={}
    )

    assert response.status_code == 422