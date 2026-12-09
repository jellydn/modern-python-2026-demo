from fastapi.testclient import TestClient

from modern_python_2024_demo.main import app

client = TestClient(app)


def test_read_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "I'm alive"}


def test_read_item() -> None:
    response = client.get("/items/42", params={"q": "hello"})
    assert response.status_code == 200
    assert response.json() == {"item_id": 42, "q": "hello"}


def test_read_item_query_optional() -> None:
    response = client.get("/items/42")
    assert response.status_code == 200
    assert response.json() == {"item_id": 42, "q": None}


def test_read_item_not_int() -> None:
    response = client.get("/items/not-an-int")
    assert response.status_code == 422
