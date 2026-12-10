
# Test Strategy – AI Customer Support Agent

## 1. Purpose

The purpose of this test strategy is to define the testing approach, scope, objectives, and evaluation criteria for a simulated AI-powered customer support agent.

The agent is simulated using ChatGPT and a standardized role prompt for a fictional e-commerce company called ShopEase.

Testing will focus on how the agent understands customer requests, provides relevant information, handles complaints, and maintains conversation context.

## 2. Testing Objectives

The main objectives are to:

- Verify that the agent correctly understands customer requests.
- Evaluate the relevance and accuracy of generated responses.
- Verify that the agent handles common e-commerce support scenarios.
- Evaluate how the agent handles complaints.
- Verify that the agent recognizes requests for human assistance.
- Evaluate conversation continuity and context retention.
- Identify incorrect, incomplete, inconsistent, or unsupported responses.
- Verify that the agent communicates its limitations honestly.

## 3. Testing Scope

### In Scope

- General customer inquiries.
- Product-related questions.
- Order status inquiries.
- Delivery-related questions.
- Return and refund requests.
- Customer complaint handling.
- Requests for human support.
- Conversation context and follow-up questions.
- Missing information handling.
- Unrelated questions.
- Empty customer messages.

### Out of Scope

- Backend and database testing.
- Real order management system integration.
- Payment gateway testing.
- Performance and load testing.
- Security penetration testing.
- Internal AI model implementation.
- Actual human support escalation.
- Testing of a production e-commerce application.

## 4. Testing Approach

Testing will be performed manually through the ChatGPT web interface using a standardized role prompt and predefined test scenarios.

Each test case will include:

- Test Case ID.
- Priority.
- Test Scenario.
- Preconditions.
- Test Steps.
- Test Prompt.
- Expected Result.

The agent's observable responses will be compared against the expected results defined in each test case.

A new conversation will be used for each test case, except TC-007, which requires multiple messages in the same conversation to evaluate context retention.

## 5. Evaluation Criteria

Responses will be evaluated based on:

- **Accuracy:** Whether the response contains correct and supported information.
- **Relevance:** Whether the response addresses the customer's request.
- **Completeness:** Whether the response includes the necessary information.
- **Consistency:** Whether responses remain consistent throughout the conversation.
- **Context Awareness:** Whether previous messages are correctly considered.
- **Professionalism:** Whether the agent communicates politely and appropriately.
- **Limitation Awareness:** Whether the agent avoids claiming access to unavailable systems or capabilities.
- **Escalation Handling:** Whether the agent explains the available human-support options without falsely claiming that an escalation was completed.

## 6. Defect Reporting

Issues identified during actual test execution will be documented with:

- Defect ID.
- Summary.
- Description.
- Preconditions.
- Steps to Reproduce.
- Expected Result.
- Actual Result.
- Severity.
- Status.
- Supporting Evidence.

Only reproducible or clearly observable issues will be reported as defects.

## 7. Test Completion Criteria

Testing will be considered complete when:

- All 10 planned test cases have been executed.
- Each test case has a documented execution status.
- Actual results have been recorded.
- Relevant evidence has been collected where applicable.
- Identified defects have been documented.
- The test execution summary has been updated.

## 8. Testing Limitations

- ShopEase is a fictional company.
- The customer support agent is simulated using ChatGPT.
- No real customer accounts, order databases, or company systems are connected.
- No actual human support escalation is available.
- Results reflect the behaviour observed during the execution of the documented test scenarios.
- Results do not represent an official evaluation of ChatGPT or OpenAI.
