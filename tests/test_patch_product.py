from utils.api_client import patch_request


def test_patch_product():

    payload = {
        "title": "Producto modificado mediante PATCH"
    }

    response = patch_request("/products/1", payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Producto modificado mediante PATCH"
    