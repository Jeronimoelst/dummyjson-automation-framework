from utils.api_client import get_request


import pytest

@pytest.mark.smoke
def test_get_products_status_code():
    """Verifica que la API devuelve HTTP 200 al consultar productos."""
    response = get_request("/products")

    assert response.status_code == 200


@pytest.mark.functional
def test_get_products_structure():
    """Verifica que la respuesta contiene una lista de productos."""
    response = get_request("/products")
    data = response.json()

    assert "products" in data
    assert len(data["products"]) > 0



@pytest.mark.functional
def test_get_first_product_data():
    """Verifica que el primer producto contiene datos válidos."""
    response = get_request("/products")
    data = response.json()

    first_product = data["products"][0]

    assert "id" in first_product
    assert "title" in first_product
    assert "price" in first_product
    assert first_product["price"] > 0


@pytest.mark.functional
def test_get_product_by_id():
    """Verifica que se puede obtener un producto por su ID."""
    response = get_request("/products/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert "price" in data


@pytest.mark.negative
def test_get_product_not_found():
    """Verifica que la API devuelve HTTP 404 para un producto inexistente."""
    response = get_request("/products/9999")

    assert response.status_code == 404

    data = response.json()

    assert "message" in data