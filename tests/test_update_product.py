from utils.api_client import put_request
import pytest


@pytest.mark.functional
def test_update_product():
    """Verifica que se puede actualizar un producto correctamente."""
    payload = {
        "title": "Producto actualizado QA",
        "price": 149.99
    }

    response = put_request("/products/1", payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Producto actualizado QA"
    assert data["price"] == 149.99