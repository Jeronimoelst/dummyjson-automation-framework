from utils.api_client import put_request


def test_update_product():

    payload = {
        "title": "Producto actualizado QA",
        "price": 149.99
    }

    response = put_request("/products/1", payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Producto actualizado QA"
    assert data["price"] == 149.99