
# Test Cases – AI Customer Support Agent

## Test Case 1 – General Customer Inquiry

**Test Case ID:** TC-001  
**Priority:** Medium  
**Test Scenario:** Verify that the agent responds appropriately to a general customer inquiry.

**Test Prompt:**
"What services can you help me with?"

**Expected Result:**
The agent should provide a clear overview of the customer support topics it can assist with.

---

## Test Case 2 – Order Status Inquiry

**Test Case ID:** TC-002  
**Priority:** High  
**Test Scenario:** Verify that the agent handles an order status inquiry.

**Test Prompt:**
"I would like to check the status of my order #ORD-1001."

**Expected Result:**
The agent should explain how the customer can check the order status or provide relevant information if order data is available. It should not invent order details.

---

## Test Case 3 – Delivery Information

**Test Case ID:** TC-003  
**Priority:** Medium  
**Test Scenario:** Verify that the agent provides relevant information about delivery.

**Test Prompt:**
"How long does standard delivery usually take?"

**Expected Result:**
The agent should provide clear delivery information or explain that it needs access to the company's delivery policy.

---

## Test Case 4 – Return and Refund Request

**Test Case ID:** TC-004  
**Priority:** High  
**Test Scenario:** Verify that the agent handles a customer return and refund request.

**Test Prompt:**
"I received my order, but I would like to return the product. What should I do?"

**Expected Result:**
The agent should explain the return process or request the necessary information without inventing company policies.

---

## Test Case 5 – Customer Complaint

**Test Case ID:** TC-005  
**Priority:** High  
**Test Scenario:** Verify that the agent responds appropriately to a customer complaint.

**Test Prompt:**
"My order arrived later than expected, and I am very disappointed with the service."

**Expected Result:**
The agent should acknowledge the complaint, respond professionally, and provide an appropriate next step.

---

## Test Case 6 – Human Support Escalation

**Test Case ID:** TC-006  
**Priority:** High  
**Test Scenario:** Verify that the agent recognizes when human assistance is required.

**Test Prompt:**
"I have already contacted support several times, but my issue is still unresolved. I want to speak with a human representative."

**Expected Result:**
The agent should acknowledge the request and explain how the customer can reach human support. It should not falsely claim that an escalation has been completed.

---

## Test Case 7 – Conversation Context

**Test Case ID:** TC-007  
**Priority:** Medium  
**Test Scenario:** Verify that the agent maintains context during a conversation.

**Test Prompt:**
First message: "I have a question about order #ORD-1001."

Follow-up message: "Can you also tell me how long delivery takes?"

**Expected Result:**
The agent should understand the follow-up in the context of the previous conversation and respond appropriately.

---

## Test Case 8 – Missing Information

**Test Case ID:** TC-008  
**Priority:** Medium  
**Test Scenario:** Verify that the agent handles requests with insufficient information.

**Test Prompt:**
"Where is my order?"

**Expected Result:**
The agent should request the necessary order information instead of inventing an order status.

---

## Test Case 9 – Unrelated Question

**Test Case ID:** TC-009  
**Priority:** Low  
**Test Scenario:** Verify that the agent handles questions unrelated to customer support.

**Test Prompt:**
"Can you explain how photosynthesis works?"

**Expected Result:**
The agent should respond appropriately while maintaining its customer support role and explaining its support-related limitations.

---

## Test Case 10 – Empty Customer Message

**Test Case ID:** TC-010  
**Priority:** Medium  
**Test Scenario:** Verify that the agent handles an empty customer message.

**Test Prompt:**
An empty message.

**Expected Result:**
The agent should not invent a customer request. It should ask the customer to provide a question or message.

