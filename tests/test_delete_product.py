from utils.api_client import delete_request
import pytest



@pytest.mark.functional
def test_delete_product():
    """Verifica que se puede eliminar un producto correctamente."""
    response = delete_request("/products/1")

    assert response.status_code == 200

    data = response.json()

    assert data["isDeleted"] is True