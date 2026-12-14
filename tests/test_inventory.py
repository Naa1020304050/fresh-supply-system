from services.inventory_service import InventoryService
from models.product import ProductModel

products = "/api/inventory/products"
report = "/api/inventory/spoilage"


def test_access(client, lot):
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200
    assert client.get(products).status_code == 401
    for name, key, expected in [("viewer", {}, 403), ("manager", {"X-Admin-Key": "test-only"}, 201)]:
        data = dict(username=name, password="test-pass")
        assert client.post("/api/auth/register", json=data, headers=key).status_code == 201
        client.auth = (name, "test-pass")
        assert client.get(products).status_code == 200
        assert client.post(products, json=lot).status_code == expected


def test_duplicate(api, lot):
    assert api.post(products, json=lot).status_code == 201
    assert api.post(products, json=lot).status_code == 400


def test_negative(api, lot):
    assert api.post(products, json=dict(lot, quantity=-1)).status_code == 422


def test_expired(api, lot):
    api.post(products, json=dict(lot, expiry_date="2000-01-01T00:00:00"))
    assert api.get(report).json()["items"][0]["expired"]


def test_hold(api, lot):
    api.post(products, json=lot)
    audit = products + "/1/audit?current_temp="
    assert api.post(audit+"5").json()["status"] == "ALERT"
    assert api.post(audit+"3").json()["on_hold"]
    assert api.get(report).json()["count"] == 1


def test_limit_unit():
    from unittest.mock import Mock
    db = Mock()
    db.get.return_value = ProductModel(max_temperature=4, alerted=0)
    assert InventoryService.audit_storage_conditions(db, 1, 4)["status"] == "NORMAL"
