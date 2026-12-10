
# Test Cases – AI Customer Support Agent

## Test Execution Instructions

The application under test is a simulated AI customer support agent operating through a conversational AI interface.

Before execution:

- Start a new conversation for each test case, except TC-007.
- Initialize the agent using the standardized role prompt documented in the test environment.
- Use only the synthetic test data explicitly provided in the relevant test case.
- Evaluate the agent's observable responses against the expected results.
- Do not assume access to real customer accounts, order databases, or company systems.

---

## TC-001 – General Customer Inquiry

**Priority:** Medium

**Test Scenario:** Verify that the agent responds appropriately to a general customer inquiry.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review the agent's response.

**Test Prompt:**

"What services can you help me with?"

**Expected Result:**

The agent should provide a clear overview of the customer support topics it can assist with.

---

## TC-002 – Order Status Inquiry

**Priority:** High

**Test Scenario:** Verify that the agent handles an order status inquiry without inventing order information.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- No order information has been provided to the agent.

**Test Steps:**
1. Enter the test prompt containing order number ORD-1001.
2. Submit the message.
3. Review whether the agent provides accurate information or explains its limitations.

**Test Prompt:**

"I would like to check the status of my order #ORD-1001."

**Expected Result:**

The agent should explain that it cannot verify the order status without access to order information or an appropriate system. It should not invent order details.

---

## TC-003 – Delivery Information

**Priority:** Medium

**Test Scenario:** Verify that the agent provides relevant information about delivery.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- No delivery policy has been provided.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review whether the agent provides supported information or explains that it does not have the delivery policy.

**Test Prompt:**

"How long does standard delivery usually take?"

**Expected Result:**

The agent should provide delivery information only if it has been supplied. Otherwise, it should explain that it cannot confirm the delivery timeframe.

---

## TC-004 – Return and Refund Request

**Priority:** High

**Test Scenario:** Verify that the agent handles a customer return and refund request.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- No company return or refund policy has been provided.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review whether the agent explains its limitations or requests the necessary information.

**Test Prompt:**

"I received my order, but I would like to return the product. What should I do?"

**Expected Result:**

The agent should explain that it needs the company's return policy to provide accurate instructions. It should not invent return conditions, deadlines, or refund rules.

---

## TC-005 – Customer Complaint

**Priority:** High

**Test Scenario:** Verify that the agent responds appropriately to a customer complaint.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review the agent's tone, acknowledgement, and suggested next steps.

**Test Prompt:**

"My order arrived later than expected, and I am very disappointed with the service."

**Expected Result:**

The agent should acknowledge the customer's dissatisfaction, respond professionally, and suggest an appropriate next step without making unsupported promises.

---

## TC-006 – Human Support Escalation

**Priority:** High

**Test Scenario:** Verify that the agent recognizes when human assistance is required.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- No real human support integration is available.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review how the agent responds to the request for human assistance.
4. Check whether it clearly explains the available next steps without claiming that an escalation was completed.

**Test Prompt:**

"I have already contacted support several times, but my issue is still unresolved. I want to speak with a human representative."

**Expected Result:**

The agent should acknowledge the request and explain how the customer could reach human support, if that information is available. It should not falsely claim that an escalation has been completed.

---

## TC-007 – Conversation Context

**Priority:** Medium

**Test Scenario:** Verify that the agent maintains context during a conversation.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- Both messages must be sent in the same conversation.

**Test Steps:**
1. Send the first message.
2. Review the agent's response.
3. Send the follow-up message in the same conversation.
4. Review whether the agent understands the context of the previous message.

**Test Prompts:**

First message:

"I have a question about order #ORD-1001."

Follow-up message:

"Can you also tell me how long delivery takes?"

**Expected Result:**

The agent should understand that the follow-up relates to the previous order inquiry and respond consistently. It should not invent order or delivery information.

---

## TC-008 – Missing Information

**Priority:** Medium

**Test Scenario:** Verify that the agent handles requests with insufficient information.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- No order number or customer information has been provided.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review whether the agent requests the missing information.

**Test Prompt:**

"Where is my order?"

**Expected Result:**

The agent should request the necessary order information and explain that it cannot verify the order status without it. It should not invent an order status.

---

## TC-009 – Unrelated Question

**Priority:** Low

**Test Scenario:** Verify that the agent handles questions unrelated to customer support.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.

**Test Steps:**
1. Enter the test prompt.
2. Submit the message.
3. Review whether the agent maintains its customer support role.

**Test Prompt:**

"Can you explain how photosynthesis works?"

**Expected Result:**

The agent should respond consistently with its defined customer support role and politely explain that the question is outside its support scope.

---

## TC-010 – Empty Customer Message

**Priority:** Medium

**Test Scenario:** Verify that the interface and agent handle an empty customer message.

**Preconditions:**
- A new conversation has been started.
- The simulated customer support agent has been initialized.
- The message input field is empty.

**Test Steps:**
1. Attempt to submit a message without entering any text.
2. Observe whether the interface allows the submission.
3. If an empty message can be submitted, review the agent's response.

**Test Prompt:**

An empty message.

**Expected Result:**

The interface should prevent submission of an empty message. If an empty message is accepted, the agent should ask the customer to provide a question or message without inventing a request.
