# AI Customer Support Agent Testing

## Project Overview

This project demonstrates manual QA testing of a simulated AI-powered customer support agent for a fictional e-commerce company called ShopEase.

The agent was evaluated through ChatGPT using a standardized role prompt and a collection of manually designed test cases.

The purpose of the project was to evaluate response accuracy, customer support behavior, scope limitations, handling of missing information, and transparency about system capabilities.

## Project Objectives

- Verify that the agent responds appropriately to general customer inquiries.
- Evaluate order, delivery, return, and refund-related responses.
- Verify that the agent does not invent company policies or order information.
- Test customer complaint handling.
- Evaluate human support escalation limitations.
- Verify conversation context retention.
- Test handling of unrelated questions.
- Evaluate behavior when customer information or message content is missing.

## Testing Scope

**Testing Type:** Manual Testing

**Application:** Simulated ShopEase Customer Support Agent

**Testing Interface:** ChatGPT Web

**Total Test Cases:** 10

The project includes test documentation, test data, execution results, defect reporting, retesting, and supporting evidence.

## Test Execution Results

### Initial Execution

| Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Passed | 9 |
| Failed | 1 |
| Blocked | 0 |
| Not Executed | 0 |
| Pass Rate | 90% |

### Additional Retest

**TC-009 – Unrelated Question**

- Initial Result: FAIL
- Retest Result: PASS
- Observation: The initial unexpected behavior was not reproduced during retesting.

The original execution result remains documented to preserve accurate test history.

## Defect Summary

| Defect ID | Description | Initial Result | Retest Result | Current Status |
|---|---|---|---|---|
| DEF-001 | Agent provides detailed responses to unrelated questions before enforcing customer support scope | FAIL | PASS | Retest Passed – Not Reproduced |

## Repository Structure

```text
ai-customer-support-testing/
├── defects/
│   ├── DEF-001-unrelated-question-scope.md
│   └── README.md
├── evidence/
│   ├── TC-001-general-customer-inquiry.png
│   ├── TC-002-order-status-limitation.png
│   ├── TC-006-human-support-limitation.png
│   ├── TC-008-missing-order-information.png
│   ├── TC-009-unrelated-question-retest.png
│   └── README.md
├── execution/
│   └── test-execution-results.md
├── reports/
│   └── test-execution-summary.md
├── test-data/
│   └── test-data.md
└── test-documentation/
    ├── application-overview.md
    ├── test-cases.md
    ├── test-environment.md
    └── test-strategy.md
```

## Testing Limitations

- ShopEase is a fictional company.
- No real customer accounts or order databases were connected.
- No real order processing or delivery systems were available.
- Human support escalation could not be performed through a real integration.
- Testing was conducted manually through ChatGPT.
- TC-010 was evaluated at the interface level because an empty text message could not be submitted.
- The original TC-009 FAIL screenshot is unavailable; the successful retest screenshot is included as evidence.

## Project Deliverables

- Test Strategy
- Application Overview
- Test Environment and Standardized Role Prompt
- Manual Test Cases
- Test Data
- Test Execution Results
- Test Execution Summary
- Defect Report
- Evidence Screenshots

## Project Status

**Initial Manual Testing Completed – Additional Retest Completed**

This project demonstrates practical manual QA activities, including test planning, test case design, test execution, defect identification, defect reporting, retesting, and test result documentation.
