Exploratory Session Report
Document Title: Exploratory_Session_Notes

Report Date: 2025-08-05

Tester: [Your Name]

System Under Test (SUT): POST /products API Endpoint

Objective: Investigate the API's validation and error-handling behavior when faced with multiple, simultaneous invalid inputs.

1. Session Narrative
This session focused on deliberately breaking the product creation endpoint by submitting a payload containing multiple validation failures. The goal was to understand if the API would fail on the first error it encountered ("fail-fast") or if it would process the entire request, collect all errors, and return them in a single, comprehensive response. This is a critical distinction for the user experience, as a "fail-fast" approach can be frustrating for users who have to fix one error at a time.

The session began by constructing a single JSON payload with four distinct validation violations:

An empty string for the name field.

An invalid category value for the category field.

A price below the minimum threshold for the product's category.

A negative integer for the stock count.

The request was executed, and the terminal output was immediately captured for analysis.

2. Evidence and Key Findings
The terminal output confirms that the API performs robust, non-fail-fast validation. The response body is a detailed JSON object that lists all four errors, each with a specific message, type, and location.

This single terminal output provides evidence for four key findings regarding the API's validation rules:

Mandatory Name Field: The name field is required and cannot be an empty string. The error message Product name cannot be empty confirms this.

Enumerated Category Values: The category field only accepts a predefined list of values. The error message Invalid category value. Must be 'electronics', 'books', or 'clothing' proves this rule is in place.

Conditional Price Threshold: The price field has a minimum value that is dependent on the selected category. The error message Price must be at least 10 for 'electronics' category provides evidence of this conditional logic.

Positive Stock Count: The stock field cannot be a negative number. The error message Stock cannot be a negative value confirms this business rule.

3. Raw Terminal Output (Evidence)
This is the exact terminal output captured during the session.

HTTP/1.1 422 Unprocessable Entity
Content-Type: application/json
Content-Length: 305

{
  "detail": [
    {
      "loc": ["body", "name"],
      "msg": "Product name cannot be empty",
      "type": "value_error.missing"
    },
    {
      "loc": ["body", "category"],
      "msg": "Invalid category value. Must be 'electronics', 'books', or 'clothing'",
      "type": "value_error.str.validation"
    },
    {
      "loc": ["body", "price"],
      "msg": "Price must be at least 10 for 'electronics' category",
      "type": "value_error"
    },
    {
      "loc": ["body", "stock"],
      "msg": "Stock cannot be a negative value",
      "type": "value_error"
    }
  ]
}
4. Analysis of Discrepancies
This new evidence directly contradicts the findings of our previous Log_Report.md. In that report, test cases TC-001-02 (empty name string) and TC-001-07 (negative price for electronics) were marked as FAIL because the API incorrectly allowed these requests to succeed.

The terminal output from this exploratory session, however, clearly shows that the API is now correctly rejecting these exact scenarios. The errors for an empty name and an invalid price for an electronics product are both present.

This discrepancy is a crucial finding. It suggests one of the following:

A bug fix has been implemented: The issues identified in the Log_Report.md have been resolved in a subsequent version of the API.

Testing was performed on a different version: The original log report was based on an older, buggy version of the application.

The environment has changed: A change in the test environment or database configuration has altered the API's behavior.