from utils.api_client import delete_request


def test_delete_product():
    response = delete_request("/products/1")

    assert response.status_code == 200

    data = response.json()

    assert data["isDeleted"] is True