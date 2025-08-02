Product Inventory API - Comprehensive Test Plan
Document Information
Document ID: PTI-API-TP-001

Version: 1.0

Author: Baranitharan M

Creation Date: july 31, 2025

Last Updated: August 1, 2025



1. Introduction
1.1 Purpose
The purpose of this document is to outline a comprehensive test plan for the Product Inventory API. This plan defines the scope, objectives, strategy, resources, and deliverables required to ensure the quality and reliability of the API's endpoints.

1.2 Scope
This test plan covers the functional and validation testing of all five core API endpoints: POST, GET, PUT, and DELETE. Testing will be performed using a black-box approach, focusing on the external behavior of the API.

In Scope:

Functional Testing: Verifying that each endpoint performs its intended CRUD operation correctly.

Validation Testing: Ensuring all data validation rules (e.g., category, price, stock constraints) are enforced.

Negative Testing: Confirming the API handles invalid requests gracefully with appropriate error codes.

Boundary Value Analysis: Testing with boundary values for price and stock.

Out of Scope:

Performance, load, or stress testing.

Security testing (e.g., SQL injection, authentication).

Front-end integration testing.



2. Test Objectives
The primary objectives of the testing process are to:

Verify that all API endpoints function as defined in the project requirements.

Confirm that data validation rules for product creation and updates are correctly enforced.

Validate the unique business logic that restricts stock updates to once per calendar day.

Ensure proper error handling for invalid requests and non-existent resources (e.g., 404 Not Found).

Confirm that data persistence to products.json works correctly.

Verify that the application logs stock updates to inventory.log as expected.



3. Test Strategy
3.1 Test Approach
The testing will be conducted using a combination of automated and manual methods:

Automated Unit/Integration Tests: A suite of automated tests, written with pytest, will be executed to cover the majority of the API's functionality, including happy paths and common failure scenarios. A dedicated test fixture will be used to ensure a clean state for each test.

Manual API Testing: The API will be manually tested using a tool like Postman to verify the endpoints and visually inspect the request/response payloads and status codes.



3.2 Test Environment
Software:

Operating System: Windows, Linux, or macOS.

Python Version: Python 3.10.11 or higher.

Frameworks/Libraries: FastAPI, Uvicorn, pytest, requests.

Tools: Postman for manual testing.

Configuration:
The API server must be running locally on http://127.0.0.1:8000.



4. Detailed Test Cases
4.1 Scenario: POST /products (Product Creation)
Test Case ID

Test Data

Expected Outcome


TC-001-01

Positive Test: Create a new product with all valid fields.

{"name": "E-Reader", "category": "electronics", "price": 199.99, "stock": 50}

HTTP 201 Created with the new product details, including a valid id.



TC-001-02

Negative Test: Create a product with an empty name string.

{"name": "", "category": "books", "price": 10.00, "stock": 5}

HTTP 422 Unprocessable Entity with a clear "name cannot be empty" error message.



TC-001-03

Boundary Test: Create an electronics product with the minimum valid price.

{"name": "Cable", "category": "electronics", "price": 10.00, "stock": 100}

HTTP 201 Created.



TC-001-04

Negative Boundary Test: Create an electronics product with a price just below the minimum.

{"name": "Adapter", "category": "electronics", "price": 9.99, "stock": 100}

HTTP 422 Unprocessable Entity with a "price must be at least 10" error.



TC-001-05

Negative Test: Create a product with a name that is longer than the maximum allowed length (100 characters).

{"name": "a"*101, "category": "clothing", "price": 20.00, "stock": 10}

HTTP 422 Unprocessable Entity with an error message about the name length.



TC-001-06

Positive Test: Create a product with a price of zero (valid for non-electronics categories).

{"name": "Free Item", "category": "clothing", "price": 0, "stock": 10}

HTTP 201 Created.



TC-001-07

Negative Test: Create an electronics product with a negative price.

{"name": "Invalid Price Item", "category": "electronics", "price": -10.00, "stock": 10}

HTTP 422 Unprocessable Entity with a validation error message.



4.2 Scenario: GET /products/{id} (Product Retrieval)
Test Case ID

Description

Pre-requisites

Expected Outcome



TC-002-01

Positive Test: Retrieve a single product by its existing ID.

A product with a known ID must exist.

HTTP 200 OK with the full product object.



TC-002-02

Negative Test: Attempt to retrieve a product that does not exist.

No product with the requested ID exists.

HTTP 404 Not Found with a "Product not found" message.



TC-002-03

Edge Case: Check that the API returns all products.

Multiple products exist.

HTTP 200 OK with a JSON list of all products.



4.3 Scenario: PUT /products/{id} (Product Update)
Test Case ID

Description

Pre-requisites

Expected Outcome



TC-003-01

Positive Test: Update a product's stock, name, price, and category.

A product with a known ID exists.

HTTP 200 OK with the fully updated product object.



TC-003-02

Positive Test: Update only the price of a product.

A product with a known ID exists.

HTTP 200 OK with the product object reflecting only the price change.



TC-003-03

Negative Test: Daily Stock Update Limit: Attempt to update the (stock,price,name,catagory) a second time on the same day.

The stock for a product has already been updated today.

HTTP 400 Bad Request with an error message about the daily limit.



TC-003-04

Negative Test: Invalid ID: Attempt to update a product with an ID that does not exist.

No product with the requested ID exists.

HTTP 404 Not Found with a "Product not found" error.



4.4 Scenario: DELETE /products/{id} (Product Deletion)
Test Case ID

Description

Pre-requisites

Expected Outcome

TC-004-01

Positive Test: Delete a product by its ID and verify it's gone.

A product with a known ID exists.

HTTP 204 No Content, and a subsequent GET request to the same ID returns 404 Not Found.



TC-004-02

Negative Test: Attempt to delete a product with an ID that does not exist.

No product with the requested ID exists.

HTTP 404 Not Found with a "Product not found" error.



5. Risks and Dependencies
Risk: The API server crashes unexpectedly during testing.

Mitigation: The server will be run with the --reload flag, allowing for automatic restarts upon code changes.

Dependency: The main.py and routes.py files must be correctly configured to run the server.

6. Entry and Exit Criteria
Entry Criteria: The API must be deployed and accessible at http://127.0.0.1:8000. All required Python packages must be installed.

Exit Criteria: All critical test cases must pass. Any identified bugs must be documented. The team has a high level of confidence in the API's stability.