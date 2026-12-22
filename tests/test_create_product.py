from utils.api_client import post_request
import pytest

@pytest.mark.functional
def test_create_product():
    """Verifica que se puede crear un producto correctamente."""
    payload = {
        "title": "Producto de prueba QA",
        "price": 99.99
    }

    response = post_request("/products/add", payload)

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Producto de prueba QA"
    assert data["price"] == 99.99