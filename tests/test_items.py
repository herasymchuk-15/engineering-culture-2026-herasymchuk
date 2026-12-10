from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_created_item_is_readable_back():
    storage.clear()

    created = client.post("/items", json={"title": "Перший запис"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    assert client.get("/items").json() != []
    assert client.get(f"/items/{item_id}").json()["title"] == "Перший запис"


def test_patch_item_updates_only_provided_fields():
    storage.clear()

    created = client.post(
        "/items",
        json={"title": "Піца на компанію", "description": "Вечір п'ятниці"},
    )
    item_id = created.json()["id"]

    updated = client.patch(f"/items/{item_id}", json={"status": "done"})
    assert updated.status_code == 200
    body = updated.json()
    assert body["title"] == "Піца на компанію"
    assert body["description"] == "Вечір п'ятниці"
    assert body["status"] == "done"


def test_patch_nonexistent_item_returns_404():
    storage.clear()

    response = client.patch("/items/999", json={"title": "Нова назва"})
    assert response.status_code == 404


def test_delete_item_returns_204_and_removes_item():
    storage.clear()

    created = client.post("/items", json={"title": "Дубль витрати"})
    item_id = created.json()["id"]

    deleted = client.delete(f"/items/{item_id}")
    assert deleted.status_code == 204
    assert client.get("/items").json() == []


def test_delete_item_twice_returns_404():
    storage.clear()

    created = client.post("/items", json={"title": "Помилковий запис"})
    item_id = created.json()["id"]

    assert client.delete(f"/items/{item_id}").status_code == 204
    assert client.delete(f"/items/{item_id}").status_code == 404