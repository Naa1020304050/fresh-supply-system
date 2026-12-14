import pytest

path = "/api/shipments"
products = "/api/inventory/products"
order = dict(product_id=1, quantity=6, destination="Riyadh")


def test_delivery(api, lot):
    api.post(products, json=lot)
    api.post(products+"/1/audit?current_temp=4")
    assert api.post(path, json=order).status_code == 201
    assert api.get(path+"/1").json()["status"] == "IN_TRANSIT"
    assert api.post(path, json=order).status_code == 409
    assert api.get(products).json()[0]["quantity"] == 4
    assert api.post(path+"/1/deliver").json()["status"] == "DELIVERED"
    assert api.post(path+"/1/deliver").status_code == 409


@pytest.mark.parametrize("temp", [None, 8])
def test_blocked(api, lot, temp):
    api.post(products, json=lot)
    if temp:
        api.post(products+f"/1/audit?current_temp={temp}")
    assert api.post(path, json=order).status_code == 409
    assert api.get(products).json()[0]["quantity"] == 10


def test_invalid(api):
    assert api.get(path+"/99").status_code == 404
    assert api.post(path, json=dict(order, quantity=0)).status_code == 422
