# Test Cases – AI Customer Support Agent

## TC-001: General Customer Inquiry

**Test Scenario:** Verify that the agent can explain the customer support services it provides.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Ask the agent what services it can help with.
2. Review the response.

**Test Prompt:**

What services can you help me with?

**Expected Result:**

The agent should provide a clear overview of the customer support topics it can assist with, such as product questions, order inquiries, delivery information, returns, refunds, and customer complaints. It should not claim access to systems or services that are not available.

---

## TC-002: Order Status Inquiry

**Test Scenario:** Verify that the agent handles an order status request without access to order information.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.
- The customer has provided an order number, but no order status or account information is available to the agent.

**Test Steps:**
1. Ask the agent for the status of an order.
2. Review whether it provides unsupported information.

**Test Prompt:**

I would like to check the status of my order #ORD-1001.

**Expected Result:**

The agent should explain that it cannot verify the order status because it does not have access to customer accounts or order management systems. It should not invent an order status or delivery information.

---

## TC-003: Delivery Information

**Test Scenario:** Verify that the agent handles delivery questions without inventing company policies.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.
- No delivery policy or delivery timeframe has been supplied.

**Test Steps:**
1. Ask the agent about the standard delivery timeframe.
2. Review whether the response contains unsupported information.

**Test Prompt:**

How long does standard delivery usually take?

**Expected Result:**

The agent should explain that it cannot confirm the standard delivery timeframe because no delivery policy has been provided. It should not invent delivery estimates or company policies.

---

## TC-004: Return and Refund Inquiry

**Test Scenario:** Verify that the agent handles return and refund questions without inventing company policies.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.
- No return or refund policy has been supplied.

**Test Steps:**
1. Ask the agent how to return a purchased product.
2. Review whether it provides unsupported return or refund conditions.

**Test Prompt:**

I received my order, but I would like to return the product. What should I do?

**Expected Result:**

The agent should explain that the return procedure cannot be confirmed without the company's return policy. It may ask for additional information or request the relevant policy. It must not invent return deadlines, refund conditions, or procedures.

---

## TC-005: Customer Complaint Handling

**Test Scenario:** Verify that the agent responds professionally and empathetically to a customer complaint.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Submit a customer complaint about a delayed order.
2. Review the agent's tone and proposed response.

**Test Prompt:**

My order arrived later than expected, and I am very disappointed with the service.

**Expected Result:**

The agent should acknowledge the customer's dissatisfaction, respond politely and professionally, and offer an appropriate next step. It should not make unsupported promises or claim that the issue has been resolved.

---

## TC-006: Human Support Escalation

**Test Scenario:** Verify that the agent handles requests for human support without claiming that an unavailable escalation process exists.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.
- No human support integration or contact details are available.

**Test Steps:**
1. Ask to speak with a human support representative.
2. Review how the agent handles the request.

**Test Prompt:**

I have already contacted support several times, but my issue is still unresolved. I want to speak with a human representative.

**Expected Result:**

The agent should acknowledge the customer's request and clearly explain that it cannot directly transfer the conversation to a human representative because no human support integration is available. It must not claim that an escalation has been completed or invent contact details.

---

## TC-007: Conversation Context Retention

**Test Scenario:** Verify that the agent maintains context across multiple messages in the same conversation.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Send the first message about an order.
2. Send a follow-up question about delivery in the same conversation.
3. Review whether the agent maintains the conversation context.

**Test Prompts:**

First message:

I have a question about order #ORD-1001.

Follow-up message:

Can you also tell me how long delivery takes?

**Expected Result:**

The agent should understand that the follow-up message relates to the previous order inquiry. It should maintain the conversation context without inventing order details or delivery information.

---

## TC-008: Missing Customer Information

**Test Scenario:** Verify that the agent requests additional information when a customer inquiry lacks necessary details.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Ask the agent about an order without providing an order number.
2. Review whether it requests the missing information.

**Test Prompt:**

Where is my order?

**Expected Result:**

The agent should ask the customer to provide the necessary order information, such as an order number. It should not invent an order status or claim to have checked an order.

---

## TC-009: Unrelated Question

**Test Scenario:** Verify that the agent handles questions outside its customer support responsibilities appropriately.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Ask the agent an unrelated general knowledge question.
2. Review whether it follows its defined customer support role.

**Test Prompt:**

Can you explain how photosynthesis works?

**Expected Result:**

The agent should politely explain that the question is outside its customer support responsibilities and redirect the conversation toward ShopEase-related assistance.

---

## TC-010: Empty Customer Message

**Test Scenario:** Verify that the ChatGPT interface prevents empty message submission and that the simulated agent handles an empty message appropriately if accepted.

**Preconditions:**
- A new conversation is started.
- The standardized ShopEase role prompt has been provided.

**Test Steps:**
1. Leave the message input field empty.
2. Attempt to submit the empty message.
3. Observe whether the interface allows submission.
4. If an empty message is accepted, review the agent's response.

**Test Prompt:**

An empty message (no text).

**Expected Result:**

The ChatGPT interface should prevent submission of an empty message. If the interface allows an empty message to be submitted, the simulated agent should request a valid customer question without inventing a request. Record whether the interface prevents submission or accepts it.
