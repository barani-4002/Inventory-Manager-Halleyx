# filename: routes.py

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from typing import List
from datetime import datetime, timezone
import json
import os
import logging
from logging.handlers import RotatingFileHandler

# Router instance for API endpoints
router = APIRouter()

# Name of the file for data persistence
DATA_FILE = "products.json"

# Configure logging to a file with rotation
LOG_FILE = "inventory.log"
# Clear existing handlers to prevent duplicate logs and file lock issues
if logging.root.handlers:
    for handler in logging.root.handlers:
        logging.root.removeHandler(handler)

# Create a new handler
handler = RotatingFileHandler(LOG_FILE, maxBytes=10000, backupCount=1)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logging.basicConfig(level=logging.INFO, handlers=[handler])

logger = logging.getLogger(__name__)

# In-memory database to store products
products = []
product_id_counter = 1

# Log to track stock updates per day for each product
stock_updates_log = {}

def load_data():
    """Loads product and stock log data from the JSON file on startup."""
    global products, product_id_counter, stock_updates_log
    if os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0:
        with open(DATA_FILE, "r") as f:
            try:
                data = json.load(f)
                products = data.get("products", [])
                stock_updates_log = data.get("stock_updates_log", {})
                if products:
                    product_id_counter = max(p["id"] for p in products) + 1
                else:
                    product_id_counter = 1
            except (json.JSONDecodeError, FileNotFoundError):
                # Handle empty or corrupted file
                products = []
                product_id_counter = 1
                stock_updates_log = {}
                
def save_data():
    """Saves the current state of products and stock log to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump({
            "products": products,
            "stock_updates_log": stock_updates_log
        }, f, indent=4)

def reset_state():
    """
    Resets the in-memory state of the application.
    This function is primarily for testing purposes.
    """
    global products, product_id_counter, stock_updates_log
    products = []
    stock_updates_log = {}
    product_id_counter = 1
    # Save the cleared state to the file to ensure persistence is also reset
    save_data()

def clear_logging_handlers():
    """Closes and removes all logging handlers."""
    logging.shutdown()
    for handler in logging.getLogger().handlers[:]:
        logging.getLogger().removeHandler(handler)
        handler.close()

# Load data when the application starts
load_data()

class ProductBase(BaseModel):
    """Base model for a product with validation rules."""
    name: str = Field(..., max_length=100, description="Name of the product")
    category: str = Field(..., description="Category of the product")
    price: float = Field(..., ge=0, description="Price of the product, must be non-negative")
    stock: int = Field(..., ge=0, description="Stock quantity, must be non-negative")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v):
        """Validator to ensure the product name is not empty."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v

    @field_validator("category")
    @classmethod
    def validate_category(cls, v):
        """Validator to ensure the category is one of the allowed values."""
        allowed = {"electronics", "books", "clothing"}
        if v not in allowed:
            raise ValueError(f"Category must be one of {allowed}")
        return v

    @field_validator("price")
    @classmethod
    def validate_price_for_category(cls, v, info):
        """
        Custom validator for the price.
        Electronics products must have a price of at least 10.
        """
        if info.data.get("category") == "electronics" and v < 10:
            raise ValueError("Price must be at least 10 for electronics")
        return v

class Product(ProductBase):
    """Model for a product, including the auto-generated ID."""
    id: int = Field(..., description="Unique identifier for the product")

def can_update_stock(product_id: int):
    """
    Checks if a product's stock has already been updated today.
    Returns True if update is allowed, False otherwise.
    """
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    logger.info(f"Stock update attempted for product ID: {product_id} at {datetime.now(timezone.utc)}")

    if stock_updates_log.get(str(product_id)) == today:
        logger.warning(f"Stock update for product ID: {product_id} failed. Reason: Already updated today.")
        return False, "Stock can only be updated once per calendar day."

    stock_updates_log[str(product_id)] = today
    logger.info(f"Stock for product ID: {product_id} updated successfully.")
    return True, None

@router.get("/products", response_model=List[Product], tags=["products"])
def get_all_products():
    """Retrieves a list of all products in the inventory."""
    return products

@router.get("/products/{product_id}", response_model=Product, tags=["products"])
def get_product(product_id: int):
    """Retrieves a single product by its unique ID."""
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

@router.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED, tags=["products"])
def create_product(product: ProductBase):
    """Creates a new product in the inventory."""
    global product_id_counter
    new_product = product.model_dump()
    new_product["id"] = product_id_counter
    products.append(new_product)
    product_id_counter += 1
    save_data()  # Save data after a new product is created
    return new_product

@router.put("/products/{product_id}", response_model=Product, tags=["products"])
def update_product(product_id: int, updated_product_data: ProductBase):
    """
    Updates an existing product by its ID. Requires a full product payload.
    """
    for i, product_dict in enumerate(products):
        if product_dict["id"] == product_id:
            if updated_product_data.stock != product_dict.get("stock"):
                can_update, error_message = can_update_stock(product_id)
                if not can_update:
                    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error_message)

            new_product_dict = updated_product_data.model_dump()
            new_product_dict["id"] = product_id
            products[i] = new_product_dict
            save_data()  # Save data after a product is updated
            return products[i]
            
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["products"])
def delete_product(product_id: int):
    """Deletes a product by its ID."""
    for i, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(i)
            save_data()  # Save data after a product is deleted
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
