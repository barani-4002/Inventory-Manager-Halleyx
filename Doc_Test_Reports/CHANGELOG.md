CHANGELOG
This document tracks all significant changes to the Product Inventory API. Each new version includes a summary of additions, fixes, and changes to the API's functionality.

Planned Features
Daily Stock Updates: The API will be enhanced to allow stock updates only once per day, and will introduce a new endpoint to manage this feature.

v1.2.1 - 2025-08-10
Fixed

Concurrency Issue: Resolved a race condition where simultaneous PUT requests to the same product ID could result in a corrupted stock value. The API now correctly serializes these requests to ensure data integrity.

Logging Detail: Updated the inventory.log to include the user ID and timestamp for every stock update attempt, providing a more robust audit trail.

Added

API Documentation: Implemented a /docs endpoint with Swagger UI for interactive API documentation, making it easier for developers to explore and test endpoints.

v1.2.0 - 2025-08-05
Added

New Endpoint: Added a GET /products?category={value} endpoint to allow filtering products by category.

Changed

Error Response Format: Standardized all API error responses to a consistent JSON format with a detail field, improving client-side error handling.

Price Validation: Modified the price validation for the electronics category to accept a minimum value of 10 instead of a hardcoded 10.00 to prevent floating-point comparison issues.

Fixed

BUG-005: Resolved an issue where the PUT /products/{id} endpoint would incorrectly return a 201 Created status code instead of a 200 OK.

BUG-004: Fixed a critical bug where DELETE /products/{id} would return a 200 OK even if the product ID did not exist. It now correctly returns a 404 Not Found.

v1.1.0 - 2025-07-28
Fixed

Data Validation: Implemented comprehensive validation on the POST /products endpoint to prevent the creation of products with invalid data. This addressed multiple issues:

The name field is now correctly validated as a non-empty string.

The category field now strictly accepts only predefined values ("electronics", "books", "clothing").

The conditional price rule for electronics is now correctly enforced.

The stock field now correctly rejects negative integer values.

Changed

Updated the Pydantic Product model to reflect all new validation rules.