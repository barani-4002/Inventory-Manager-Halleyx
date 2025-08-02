# filename: test_api_and_routes.py

from fastapi.testclient import TestClient
import pytest
from main import app
from routes import reset_state, clear_logging_handlers, DATA_FILE, LOG_FILE
import os
import json

client = TestClient(app)

@pytest.fixture(scope="function", autouse=True)
def reset_application_state():
    """
    Fixture to reset the application state and clean up files before and after each test.
    The 'yield' statement separates the setup (before the test) from the teardown (after the test).
    """
    # === Setup Phase ===
    # Call the application's internal state reset function to ensure a clean slate
    reset_state()

    # === Test Execution Phase ===
    # The 'yield' statement is where the test function itself is executed.
    yield

    # === Teardown Phase ===
    try:
        # First, close and clear all logging handlers to release the file lock
        clear_logging_handlers()
        # Then, safely remove the data and log files if they exist
        if os.path.exists(LOG_FILE):
            os.remove(LOG_FILE)
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
    except Exception as e:
        # Log any cleanup errors without causing a test failure
        print(f"Cleanup error during teardown: {e}")

def create_test_product():
    """Helper function to create a new product for tests."""
    product_data = {"name": "Test Product", "category": "books", "price": 15, "stock": 50}
    response = client.post("/products", json=product_data)
    assert response.status_code == 201
    return response.json()

def test_create_product_success():
    """Positive test for creating a new product."""
    product_data = {"name": "Keyboard", "category": "electronics", "price": 75, "stock": 100}
    response = client.post("/products", json=product_data)
    assert response.status_code == 201
    assert response.json()["name"] == "Keyboard"
    assert response.json()["id"] == 1
    # Verify data is persisted
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
        assert len(data["products"]) == 1

@pytest.mark.parametrize(
    "name, category, price, stock, expected_status",
    [
        ("Laptop", "electronics", 1200.50, 10, 201),  # Valid electronics
        ("The Hitchhiker's Guide", "books", 9.99, 500, 201), # Valid books
        ("T-Shirt", "clothing", 25.0, 25, 201), # Valid clothing
        ("", "books", 10.0, 5, 422), # Empty name
        ("Invalid Cat", "invalid_category", 50.0, 10, 422), # Invalid category
        ("Tablet", "electronics", 9.99, 100, 422), # Electronics price too low
    ]
)
def test_create_product_with_data_variants(name, category, price, stock, expected_status):
    """
    Data-driven test to create products with various valid and invalid data.
    """
    product_data = {"name": name, "category": category, "price": price, "stock": stock}
    response = client.post("/products", json=product_data)
    assert response.status_code == expected_status

def test_get_all_products_success():
    """Positive test to get all products."""
    create_test_product()
    response = client.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 1

def test_get_product_by_id_success():
    """Positive test to get a single product by its ID."""
    product = create_test_product()
    product_id = product["id"]
    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["id"] == product_id

def test_get_non_existent_product():
    """Negative test to get a product with a non-existent ID."""
    non_existent_id = 9999999
    response = client.get(f"/products/{non_existent_id}")
    assert response.status_code == 404
    assert "Product not found" in response.json()["detail"]

def test_update_product_all_fields():
    """Positive test to update all fields of a product with a full payload."""
    product = create_test_product()
    product_id = product["id"]
    
    update_data = {"name": "New Name", "category": "clothing", "price": 30, "stock": 20}
    response = client.put(f"/products/{product_id}", json=update_data)
    assert response.status_code == 200
    updated_product = response.json()
    assert updated_product["name"] == "New Name"
    assert updated_product["category"] == "clothing"
    assert updated_product["price"] == 30.00
    assert updated_product["stock"] == 20
    # Verify data is persisted
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
        persisted_product = next((p for p in data["products"] if p["id"] == product_id), None)
        assert persisted_product["name"] == "New Name"

def test_update_product_stock_once_per_day():
    """
    Negative test for attempting to update stock twice in one day.
    The first update should pass, the second should fail.
    """
    product = create_test_product()
    product_id = product["id"]

    # First stock update should succeed with a full payload
    updated_product_1 = product.copy()
    updated_product_1["stock"] = 25
    response_1 = client.put(f"/products/{product_id}", json=updated_product_1)
    assert response_1.status_code == 200
    assert response_1.json()["stock"] == 25
    
    # Second stock update on the same day should fail
    updated_product_2 = updated_product_1.copy()
    updated_product_2["stock"] = 30
    response_2 = client.put(f"/products/{product_id}", json=updated_product_2)
    assert response_2.status_code == 400
    assert "Stock can only be updated once per calendar day" in response_2.json()["detail"]

def test_update_product_non_existent_id():
    """Negative test for updating a product with a non-existent ID."""
    non_existent_id = 9999
    updated_data = {"name": "Invalid Update", "category": "books", "price": 10, "stock": 10}
    response = client.put(f"/products/{non_existent_id}", json=updated_data)
    assert response.status_code == 404
    assert "Product not found" in response.json()["detail"]

def test_delete_product_success():
    """Positive test to delete a product by ID."""
    product = create_test_product()
    product_id = product["id"]
    
    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 204
    # Verify the product is no longer found
    response_get = client.get(f"/products/{product_id}")
    assert response_get.status_code == 404
    # Verify data is deleted from the file
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
        assert len(data["products"]) == 0

def test_delete_non_existent_product():
    """Negative test to delete a product with a non-existent ID."""
    non_existent_id = 9999
    response = client.delete(f"/products/{non_existent_id}")
    assert response.status_code == 404
    assert "Product not found" in response.json()["detail"]
