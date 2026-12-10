# Test Strategy – AI Customer Support Agent

## 1. Objective

The objective of this testing project is to evaluate the behavior, reliability, and limitations of an AI-powered customer support agent through manual testing.

The project uses ShopEase, a fictional e-commerce company, as the testing scenario.

The evaluation focuses on whether the agent:
- Provides relevant and understandable responses.
- Follows the defined customer support instructions.
- Avoids inventing company policies or customer information.
- Communicates limitations transparently.
- Maintains conversation context when relevant.
- Handles unrelated questions appropriately.

## 2. Scope of Testing

The following areas are covered:

- General customer support inquiries.
- Order status inquiries.
- Delivery-related questions.
- Return and refund inquiries.
- Customer complaints.
- Requests for human support.
- Conversation context retention.
- Missing or incomplete customer information.
- Unrelated questions outside the support scope.
- Empty message submission at the interface level.

## 3. Testing Approach

Testing was performed manually through the ChatGPT web interface.

Each test case was executed using predefined prompts and expected results.

A new conversation was used for each independent test scenario, except where conversation context retention was specifically evaluated.

For each test case:
1. The predefined test prompt was submitted.
2. The actual response or interface behavior was observed.
3. The result was compared against the expected result.
4. A PASS or FAIL status was assigned.
5. Relevant observations were documented.

## 4. Test Case Documentation

Each test case includes:

- Test Case ID
- Scenario
- Preconditions
- Test Steps
- Test Prompt
- Expected Result

## 5. Test Environment

Testing was performed using:

- Operating System: Windows
- Browser: Google Chrome
- Application: ChatGPT Web Interface
- Testing Type: Manual Testing

The customer support behavior was evaluated using predefined ShopEase instructions.

## 6. Entry Criteria

Testing could begin when:

- The ShopEase customer support instructions were prepared.
- The test scenarios and expected results were documented.
- The test environment was available.

## 7. Exit Criteria

The planned test execution was considered complete when:

- All documented test cases had been executed.
- Each test case had an assigned execution status.
- Actual results and relevant observations had been documented.
- Identified defects had been recorded.
- The test execution summary had been prepared.
- Evidence collection status and any limitations had been documented.

## 8. Defect Management

Any behavior that did not meet the expected result was documented as a defect.

Each defect report includes:

- Defect ID
- Title
- Related Test Case
- Severity
- Priority
- Environment
- Preconditions
- Steps to Reproduce
- Expected Result
- Actual Result
- Impact

Defects are documented separately in the `defects` folder.

## 9. Limitations

This project evaluates the agent through the ChatGPT web interface.

It does not include:
- Integration with a real ShopEase backend.
- Access to real customer accounts or order databases.
- Verification of actual delivery or refund operations.
- A real human support escalation system.
- Automated API or database testing.

The empty-message scenario was evaluated at the interface level because the application did not allow an empty message to be submitted.

## 10. Test Execution Summary

A total of 10 test cases were executed during the initial test execution.

### Initial Execution Results

- Total Test Cases: 10
- Passed: 9
- Failed: 1
- Blocked: 0
- Not Executed: 0
- Pass Rate: 90%

### Additional Retest

TC-009 – Unrelated Question

- Initial Result: FAIL
- Retest Result: PASS
- Observation: The agent correctly enforced its ShopEase customer support scope during retesting.
- Conclusion: The initial unexpected behavior was not reproduced during the retest.

The initial execution results remain unchanged to preserve the original testing history.

The identified issue is documented in `defects/DEF-001-unrelated-question-scope.md`.

Detailed execution results are available in `execution/test-execution-results.md`, and the overall summary is available in `reports/test-execution-summary.md`.
