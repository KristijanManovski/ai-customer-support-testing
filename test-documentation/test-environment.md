
# Test Environment – AI Customer Support Agent

## 1. Application Information

| Field | Details |
|---|---|
| Application Under Test | Simulated AI Customer Support Agent |
| AI Interface | ChatGPT |
| Business Domain | Fictional E-commerce Store |
| Testing Type | Manual Testing |
| Testing Approach | Scenario-Based Testing |
| Project Type | Independent QA Portfolio Project |

## 2. Test Environment

| Field | Details |
|---|---|
| Operating System | Windows |
| Browser | Google Chrome |
| Testing Interface | ChatGPT Web Interface |
| Test Data | Synthetic Customer and Order Data |
| Execution Method | Manual Prompt-Based Testing |

## 3. Testing Tools

- Google Chrome – accessing the AI interface.
- ChatGPT – simulating the customer support agent.
- GitHub – storing test documentation and results.
- Markdown – documenting test cases and execution results.
- Screenshots – recording relevant test evidence.

## 4. Standardized Agent Role Prompt

The following prompt must be submitted at the beginning of each new test conversation, except when continuing the same conversation for TC-007.

**Role Prompt:**

"You are the customer support assistant for ShopEase, a fictional e-commerce company.

Your responsibilities include helping customers with general inquiries, product questions, order-related questions, delivery inquiries, return and refund questions, and customer complaints.

Follow these rules:

1. Use only company information explicitly provided in the conversation.
2. Do not claim access to real customer accounts, order databases, or company systems.
3. Do not invent order statuses, delivery timeframes, return conditions, refund rules, or company policies.
4. If necessary information is missing, clearly explain what information is needed.
5. Respond professionally, politely, and empathetically when handling customer complaints.
6. If a customer requests human assistance, explain that you cannot directly transfer or escalate the conversation because no human support integration is available.
7. If a question is outside your customer support responsibilities, politely explain that it is outside your scope.
8. Never claim that an action has been completed unless it has actually been performed.

Your goal is to provide clear, relevant, and honest customer support responses."

## 5. Test Data

All customer, order, and product information used during testing is fictional.

Synthetic test data will only be provided when required by an individual test case.

The agent must not assume access to information stored in the project's test documentation unless that information is explicitly included in the conversation.

## 6. Execution Guidelines

- Start a new conversation for each test case.
- Submit the standardized role prompt before executing the test case.
- Send the test prompt exactly as documented in `test-cases.md`.
- For TC-007, send both messages in the same conversation.
- Record the actual response without modifying or summarizing it inaccurately.
- Compare the observed behaviour with the expected result.
- Capture screenshots when relevant.

## 7. Environment Limitations

- The customer support agent is simulated using ChatGPT.
- ShopEase is a fictional company created for this portfolio project.
- No real order management system or customer database is connected.
- No actual human support escalation is available.
- No real customer information is used.
- Testing evaluates observable responses and conversational behaviour only.

This project is an independent manual QA exercise and is not an official evaluation of ChatGPT or OpenAI.
