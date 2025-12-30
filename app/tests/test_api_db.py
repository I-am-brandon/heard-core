from uuid import UUID

def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_create_list_and_get_detail(client):
    # 1) Create list
    payload = {
        "name": "Christmas 2025",
        "owner": "Brandon",
        "description": "Family gifts",
        "occasion": "Christmas",
        "event_date": "2025-12-25T00:00:00"
    }
    res = client.post("/lists", json=payload)
    assert res.status_code in (200, 201), res.text
    created = res.json()

    # Validate response shape
    assert "id" in created
    assert "share_id" in created
    UUID(created["id"])
    UUID(created["share_id"])
    assert created["name"] == "Christmas 2025"
    assert created["owner"] == "Brandon"

    list_id = created["id"]

    # 2) Get list detail
    detail = client.get(f"/lists/{list_id}")
    assert detail.status_code == 200, detail.text
    data = detail.json()

    assert "list" in data
    assert "items" in data
    assert "stats" in data

    assert data["list"]["id"] == list_id
    assert data["stats"]["total_items"] == 0
    assert data["stats"]["purchased_items"] == 0
    assert data["stats"]["remaining_items"] == 0
    assert data["stats"]["total_estimated_cost"] == 0.0


def test_list_404(client):
    fake_id = "00000000-0000-0000-0000-000000000000"
    res = client.get(f"/lists/{fake_id}")
    assert res.status_code == 404
