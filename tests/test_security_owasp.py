from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_create_item_rejects_too_long_description():
    storage.clear()
    response = client.post("/items", json={"title": "Тест", "description": "a" * 2001})
    assert response.status_code == 422


def test_update_item_rejects_too_long_description():
    storage.clear()
    created = client.post("/items", json={"title": "Тест"}).json()
    response = client.patch(f"/items/{created['id']}", json={"description": "a" * 2001})
    assert response.status_code == 422
