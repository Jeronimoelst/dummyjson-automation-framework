from utils.api_client import get_request


def test_get_products_status_code():
    response = get_request("/products")

    assert response.status_code == 200


def test_get_products_structure():
    response = get_request("/products")
    data = response.json()

    assert "products" in data
    assert len(data["products"]) > 0


def test_get_first_product_data():
    response = get_request("/products")
    data = response.json()

    first_product = data["products"][0]

    assert "id" in first_product
    assert "title" in first_product
    assert "price" in first_product
    assert first_product["price"] > 0

def test_get_product_by_id():
    response = get_request("/products/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert "price" in data

def test_get_product_not_found():
    response = get_request("/products/9999")

    assert response.status_code == 404
    
    data = response.json()

    assert "message" in data