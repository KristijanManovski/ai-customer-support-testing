
# AI Customer Support Agent Testing

## 1. Project Overview

This project focuses on manual QA testing of a simulated AI-powered customer support agent for a fictional e-commerce company called ShopEase.

The agent is simulated using ChatGPT and a standardized role prompt.

The goal is to evaluate how the agent understands customer requests, provides relevant responses, handles complaints, maintains conversation context, and communicates its limitations.

## 2. Application Under Test

| Field | Details |
|---|---|
| Application | Simulated AI Customer Support Agent |
| AI Interface | ChatGPT |
| Fictional Company | ShopEase |
| Business Domain | E-commerce |
| Testing Type | Manual Testing |
| Testing Approach | Scenario-Based Testing |
| Project Type | Independent QA Portfolio Project |

## 3. Testing Scope

The testing activities cover:

- General customer inquiries.
- Product-related questions.
- Order status inquiries.
- Delivery information.
- Return and refund requests.
- Customer complaint handling.
- Human support requests.
- Conversation context and continuity.
- Missing information handling.
- Unrelated questions.
- Empty customer messages.

## 4. Testing Approach

Testing was performed manually through the ChatGPT web interface.

A standardized role prompt was used to simulate the ShopEase customer support agent.

Each test case included predefined preconditions, test steps, test prompts, and expected results.

The agent's actual responses were evaluated against the documented expected behaviour.

## 5. Project Structure

| Directory / File | Description |
|---|---|
| `test-documentation/` | Application overview, test environment, test strategy, and test cases |
| `test-data/` | Synthetic customer, order, and product information |
| `execution/` | Test execution results |
| `defects/` | Defect documentation |
| `evidence/` | Supporting test evidence |
| `reports/` | Test execution summary |

## 6. Test Documentation

The project includes:

- Application Overview
- Test Environment
- Test Strategy
- Test Cases
- Test Data
- Test Execution Results
- Test Execution Summary
- Defect Reports

## 7. Test Execution Results

A total of 10 manual test cases were executed.

| Execution Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Executed | 10 |
| Passed | 9 |
| Failed | 1 |
| Blocked | 0 |
| Not Executed | 0 |
| Pass Rate | 90% |

### Failed Test Case

**TC-009 – Unrelated Question**

The agent provided a detailed answer to an unrelated question before explaining that the topic was outside ShopEase's customer support responsibilities.

This behaviour did not fully meet the expected result.

The issue is documented as **DEF-001** in the `defects/` directory.

## 8. Test Data

All customer, order, and product information used in this project is fictional.

No real customer information, production data, or confidential information is used.

## 9. Project Limitations

- ShopEase is a fictional e-commerce company.
- The customer support agent is simulated using ChatGPT.
- No real order management system or customer database is connected.
- No actual human support escalation is available.
- Testing evaluates observable conversational behaviour only.
- TC-010 was evaluated at the interface level because an empty text message could not be submitted.

This project is an independent Manual QA portfolio exercise and is not an official evaluation of ChatGPT or OpenAI.

## 10. Project Status

**Status:** Manual Test Execution Completed

**Final Result:** 10 Test Cases Executed – 9 PASS, 1 FAIL

Test execution results, defect documentation, and the test summary are available in their respective directories.
