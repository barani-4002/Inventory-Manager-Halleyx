# Product Inventory API

* This project is a RESTful API built with Python and the FastAPI framework for managing a simple product inventory. It provides a robust set of endpoints to perform standard CRUD (Create, Read, Update, Delete) operations on product data. The API is designed to be reliable, with features like data persistence, custom business logic, and comprehensive logging.

# Key Features
* Pydantic Data Validation: Ensures data integrity by validating all incoming requests against predefined schemas. This includes custom validation rules, such as ensuring that the product name is not empty, the category is one of the allowed values (electronics, books, clothing), and that the price for an electronic item is at least 10.

* Unique Business Logic: Implements a core business rule that prevents a product's stock from being updated more than once per calendar day. The API correctly handles and logs any attempts to violate this rule.

* Data Persistence: All product data, including the internal counters and daily stock update logs, are automatically saved to products.json. This allows the application state to be maintained and recovered even after the server is shut down and restarted.

* File Logging: All stock update attempts and their outcomes (success or failure) are meticulously recorded in an inventory.log file, providing an essential audit trail for inventory management actions.

* Comprehensive Automated Tests: A full suite of automated tests using the pytest framework is included. These tests cover all API endpoints and validate the custom business logic, ensuring the application's reliability and stability.

# Project Structure

The project has a clear and logical file structure:

* main.py: The entry point for the FastAPI application.

* routes.py: Contains all the API endpoint definitions, Pydantic models, and core business logic.

* test/test_api_and_routes.py: The automated test suite for the API.

* products.json: The data persistence file where product information is stored.

* inventory.log: The log file that records all stock update actions.

* requirements.txt: Lists all Python dependencies required to run the project.

# How to Set Up and Run the Application
Prerequisites
Python 3.7+

# pip package manager

1. Clone the Repository (if applicable) and Install Dependencies
Navigate to the project's root directory and install the necessary packages.

# Install the core application dependencies
pip install -r requirements.txt

# Also install pytest and requests for running the tests
pip install pytest requests

2. Run the API Server
Start the API server using uvicorn. The --reload flag is useful for development as it automatically restarts the server on code changes.

- uvicorn main:app --reload

- The API will be available at http://127.0.0.1:8000

3. API Endpoints
The following endpoints are available:

  Method           Endpoint                       Description

   GET              /products                      Retrieves a list of all products in the inventory.

   POST             /products                      Creates a new product with a ProductBase payload.

   PUT              /products/{product_id}         Updates all fields of an existing product by its ID.
 
   DELETE           /products/{product_id}         Deletes a product by its ID.     

4. How to Run the Automated Tests

  To ensure the API is functioning correctly, you can run the test suite from the project's root directory.

pytest test/

The output will confirm that all tests passed, demonstrating the API's reliability.

# 5. Example Test Run Output

 (.venv) PS C:\Users\Barani\inventory_api> pytest test/
=============================================== test session starts ================================================
platform win32 -- Python 3.10.11, pytest-8.4.1, pluggy-1.6.0
rootdir: C:\Users\Barani\inventory_api
plugins: anyio-4.9.0
collected 15 items

test\test_api_and_routes.py ...............                                                             [100%]

================================================ 15 passed in 0.92s ================================================
(.venv) PS C:\Users\Barani\inventory_api>

              
# 6. Project Documentation**

docs/
├── Test_Plan.md
├── Exploratory_Test_Report.md
├── Test_Summary_Reflection_Report.md
├── Concurrency_Test_Report.md
├── Log_Report.md
├── Bug_Report.md
├── CHANGELOG.md
└── Screenshots/
    └── [screenshot_files]

* This repository includes a docs folder with comprehensive documentation that provides a full lifecycle view of the project, from planning to testing and maintenance. The key documents are:

* Test_Plan.md: Outlines the entire testing strategy for the project. This document defines the scope of testing, objectives, resources, and a detailed list of test cases for functional validation. It serves as the master blueprint for the quality assurance process.

* Exploratory_Test_Report.md: Reports on the findings from unscripted testing sessions. This document focuses on identifying unexpected behavior, edge cases, and potential bugs that may have been missed by formal, predefined test cases.

* Test_Summary_Reflection_Report.md: A high-level overview of the complete testing phase. It summarizes all test results, key findings, and provides a final assessment of the API's quality and readiness for deployment.

* Concurrency_Test_Report.md: A specialized report detailing the results of concurrency and performance tests. It evaluates how the API behaves under simultaneous requests, ensuring data integrity and stability under load.

* Bug_Report.md: A dedicated report for each specific bug found during testing. This file documents the steps to reproduce, expected vs. actual results, and the bug's status, providing an organized way to track and manage issues.

* CHANGELOG.md: A chronological list of all notable changes to the project. It includes new features, bug fixes, and other modifications, providing a clear history of the project's evolution.

* _screenshots/ (folder): Contains screenshots that visually document key aspects of the project. This may include images of the front-end UI, examples of API responses from tools like Postman, or a screenshot of the automated test suite's successful output. These visuals help to quickly understand the project's state and behavior.

* inventory.log file: This is the log file that meticulously records all stock update attempts and their outcomes (success or failure), providing an essential audit trail for inventory management actions.

* Bug and Update Management:
This section describes the files used for tracking and communicating changes to the project.

* Bug_Report.md: A dedicated report for each specific bug found during testing. This file documents the steps to reproduce, expected vs. actual results, and the bug's status, providing an organized way to track and manage issues.


##  Completed Bonus Tasks
As part of the project, all three optional bonus tasks have been completed:

*  Generation Script: A data generation script was created to produce multiple valid and invalid test product JSON files, which were used to rigorously test the API against the business rules.

* Concurrency Tests: Concurrency tests were implemented to simulate multiple simultaneous stock updates on the same product. These tests successfully verified that the once-per-day rule is correctly enforced, with the results documented in the Concurrency_Test_Report.md.

* API Logging: The API now includes detailed logging that records all stock update attempts with timestamps, providing an essential audit trail. This log data is stored in the inventory.log file.

## Project Deliverables Completed

# This project has successfully met and fulfilled all the required deliverables:

# Inventory API source code with instructions to run.

# Test plan document.

# Automated test suite and instructions.

# Exploratory testing and bug reports.

# Test summary and reflection report.

# Optional: bonus scripts or concurrency tests.
