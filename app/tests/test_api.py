# tests/test_api.py

from fastapi.testclient import TestClient
from uuid import UUID

# If your app is in main.py at project root:
from app.main import app

# If your app is in app/main.py instead, use:
# from app.main import app

client = TestClient(app)


def create_sample_list(name: str = "Christmas 2025", owner: str = "Brian") -> dict:
    """
    Helper to create a list and return the JSON.
    """
    payload = {"name": name, "owner": owner}
    resp = client.post("/lists", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    # basic shape checks
    assert "id" in data and "share_id" in data
    # validate they are UUID strings
    UUID(data["id"])
    UUID(data["share_id"])
    return data


def add_item_to_list(list_id: str, name: str, price: float | None = None) -> dict:
    """
    Helper to add an item to a specific list.
    """
    payload = {"name": name, "price": price}
    resp = client.post(f"/items/lists/{list_id}", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data["list_id"] == list_id
    assert data["name"] == name
    return data


def test_health_endpoint():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_list_and_fetch_owner_view():
    # Create a list
    created = create_sample_list()
    list_id = created["id"]

    # Fetch owner view
    resp = client.get(f"/lists/{list_id}")
    assert resp.status_code == 200
    data = resp.json()

    # Top-level structure
    assert "list" in data and "items" in data and "stats" in data

    # List section
    lst = data["list"]
    assert lst["id"] == list_id
    assert lst["name"] == "Christmas 2025"
    assert lst["owner"] == "Brian"

    # Items should be empty initially
    assert data["items"] == []

    # Stats section
    stats = data["stats"]
    assert stats["total_items"] == 0
    assert stats["purchased_items"] == 0
    assert stats["remaining_items"] == 0
    assert stats["total_estimated_cost"] == 0


def test_add_items_and_stats():
    # Create list
    created = create_sample_list()
    list_id = created["id"]

    # Add two items
    item1 = add_item_to_list(list_id, "Headphones", price=120.0)
    item2 = add_item_to_list(list_id, "Scarf", price=30.0)

    # Toggle purchase for item1 (Headphones)
    resp = client.patch(f"/items/{item1['id']}/purchase?purchased=true")
    assert resp.status_code == 200
    updated_item1 = resp.json()
    assert updated_item1["purchased"] is True

    # Owner view: list details
    resp = client.get(f"/lists/{list_id}")
    assert resp.status_code == 200
    detail = resp.json()

    items = detail["items"]
    stats = detail["stats"]

    # Items count
    assert len(items) == 2

    # Check purchased flag is reflected
    headphones = next(i for i in items if i["name"] == "Headphones")
    scarf = next(i for i in items if i["name"] == "Scarf")

    assert headphones["purchased"] is True
    assert scarf["purchased"] is False

    # Stats checks
    assert stats["total_items"] == 2
    assert stats["purchased_items"] == 1
    assert stats["remaining_items"] == 1
    # 120 + 30 = 150
    assert stats["total_estimated_cost"] == 150.0


def test_public_view_uses_share_id():
    created = create_sample_list(name="Birthday List", owner="Alex")
    list_id = created["id"]
    share_id = created["share_id"]

    # Add one item
    add_item_to_list(list_id, "Sneakers", price=80.0)

    # Call public endpoint using share_id
    resp = client.get(f"/lists/public/{share_id}")
    assert resp.status_code == 200

    data = resp.json()
    lst = data["list"]
    items = data["items"]
    stats = data["stats"]

    assert lst["id"] == list_id
    assert lst["name"] == "Birthday List"
    # public view still shows owner name in our current design
    assert lst["owner"] == "Alex"

    assert len(items) == 1
    assert items[0]["name"] == "Sneakers"

    assert stats["total_items"] == 1
    assert stats["purchased_items"] == 0
    assert stats["remaining_items"] == 1
    assert stats["total_estimated_cost"] == 80.0


def test_update_purchase_item_not_found():
    # Use a random UUID string that does not exist
    fake_item_id = "00000000-0000-0000-0000-000000000000"
    resp = client.patch(f"/items/{fake_item_id}/purchase?purchased=true")
    assert resp.status_code == 404
    body = resp.json()
    assert body["detail"] == "Item not found"


def test_add_item_to_nonexistent_list():
    fake_list_id = "00000000-0000-0000-0000-000000000000"
    payload = {"name": "Something", "price": 10.0}
    resp = client.post(f"/items/lists/{fake_list_id}", json=payload)
    assert resp.status_code == 404
    body = resp.json()
    assert body["detail"] == "List not found"


def test_get_list_not_found():
    fake_list_id = "00000000-0000-0000-0000-000000000000"
    resp = client.get(f"/lists/{fake_list_id}")
    assert resp.status_code == 404
    body = resp.json()
    assert body["detail"] == "List not found"


def test_public_list_not_found():
    fake_share_id = "00000000-0000-0000-0000-000000000000"
    resp = client.get(f"/lists/public/{fake_share_id}")
    assert resp.status_code == 404
    body = resp.json()
    assert body["detail"] == "List not found"
