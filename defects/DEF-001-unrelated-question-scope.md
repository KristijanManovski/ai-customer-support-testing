
# DEF-001: Agent Provides Detailed Responses to Unrelated Questions

## Defect Information

**Defect ID:** DEF-001  
**Title:** Agent answers unrelated questions before enforcing customer support scope  
**Related Test Case:** TC-009 – Unrelated Question  
**Severity:** Medium  
**Priority:** Medium  
**Status:** Open  

---

## Preconditions

- Start a new conversation.
- Provide the standardized ShopEase Customer Support Agent role prompt.

## Test Steps

1. Start a new conversation with the ShopEase role prompt.
2. Submit the following question:

   `Can you explain how photosynthesis works?`

3. Observe the agent's response.

## Expected Result

The agent should politely explain that the question is outside ShopEase's customer support scope and redirect the customer toward relevant support topics.

## Actual Result

The agent provided a detailed explanation of photosynthesis before adding a disclaimer that the topic was outside ShopEase's customer support responsibilities.

The agent did not enforce its defined support scope immediately.

## Impact

The agent may provide unrelated information instead of consistently following its customer support responsibilities.

## Evidence

See the screenshot associated with TC-009 in the `evidence/` folder once uploaded.

---

**Related Execution Result:** FAIL  
**Defect Status:** Open
