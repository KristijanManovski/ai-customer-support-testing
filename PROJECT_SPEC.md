# AI Customer Support RAG Agent

## 1. Project Overview

This project focuses on building and testing a functional AI-powered
customer support application for a fictional e-commerce company called ShopEase.

Unlike the original manual testing project, this version will include
a working application, backend services, a knowledge base, RAG
retrieval, and automated testing.

The application will answer customer questions using information
retrieved from an approved ShopEase knowledge base.

## 2. Main Objective

Build a reliable AI customer support agent that:

- Answers questions using approved company information.
- Retrieves relevant information from a knowledge base.
- Provides source references for its answers.
- Avoids inventing company policies or customer information.
- Recognizes questions outside its support scope.
- Handles missing information appropriately.
- Supports conversation history.
- Provides a human support escalation workflow.

## 3. Fictional Business

Company: ShopEase

Business Type: E-commerce

ShopEase sells consumer products through an online store.

The company knowledge base will contain fictional but consistent
business information, including:

- Company information.
- Product information.
- Shipping policy.
- Return policy.
- Refund policy.
- Payment information.
- Frequently asked questions.
- Customer support procedures.

All business information and customer data will be fictional.

## 4. Application Features

### 4.1 Customer Chat

Customers can:

- Submit questions.
- Receive AI-generated answers.
- Ask follow-up questions.
- Continue an existing conversation.
- Request human assistance.

### 4.2 Knowledge Base

The application will use approved documents containing ShopEase information.

The system must:

- Load knowledge base documents.
- Split documents into smaller text chunks.
- Retrieve relevant chunks for a customer question.
- Provide retrieved context to the language model.
- Keep answers grounded in available information.

### 4.3 RAG Functionality

Retrieval-Augmented Generation will be used to improve answer relevance
and reduce unsupported responses.

The workflow:

1. Receive a customer question.
2. Search the knowledge base.
3. Retrieve relevant information.
4. Provide the retrieved context to the language model.
5. Generate an answer using the available context.
6. Return the answer with source references.

### 4.4 Source References

Answers based on knowledge base documents should include
references to the relevant source documents.

The application must not fabricate source references.

### 4.5 Out-of-Scope Questions

The agent must recognize questions unrelated to ShopEase customer support.

It should politely redirect the customer toward supported topics.

### 4.6 Missing Information

If the knowledge base does not contain enough information,
the agent must clearly communicate that the answer cannot be verified.

It must not invent:

- Shipping timeframes.
- Return deadlines.
- Refund conditions.
- Product specifications.
- Company policies.

### 4.7 Human Support Escalation

The application will support an escalation workflow.

When a customer requests human assistance:

- The request should be recognized.
- An escalation request should be created.
- The application should clearly communicate its status.
- The system must not claim that a real human has responded.

The initial implementation will simulate the escalation workflow.

### 4.8 Conversation History

The application should maintain conversation context
so customers can ask relevant follow-up questions.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API |
| Pydantic | Data validation |
| LLM API | AI-generated responses |
| RAG | Knowledge retrieval and grounded answers |
| PostgreSQL | Persistent application data |
| pytest | Automated testing |
| HTTPX | API testing |
| GitHub Actions | CI automation |
| GitHub | Version control and documentation |

Additional technologies will be introduced when required.

## 6. Testing Strategy

The application will be tested through multiple testing levels.

### Functional Testing

- Customer question submission.
- Relevant answer generation.
- Follow-up questions.
- Conversation history.
- Escalation requests.
- Invalid input handling.

### RAG Testing

- Retrieval relevance.
- Correct source selection.
- Missing information handling.
- Context adherence.
- Unsupported answer detection.

### API Testing

- HTTP status codes.
- Request validation.
- Response structure.
- Error handling.
- Conversation endpoints.

### AI Evaluation

- Answer relevance.
- Factual correctness.
- Groundedness.
- Hallucination resistance.
- Scope adherence.
- Response consistency.

### Regression Testing

Previously working functionality must remain functional
after application changes.

## 7. Quality Requirements

The application should:

- Return structured API responses.
- Validate incoming requests.
- Handle errors consistently.
- Avoid exposing API keys.
- Avoid inventing company information.
- Use fictional test data only.
- Include automated tests.
- Include clear documentation.

## 8. Project Limitations

- ShopEase is a fictional company.
- No real customer accounts are connected.
- No real payment processing is implemented.
- No real orders are processed.
- Human escalation is simulated.
- The application is an educational portfolio project,
  not a production e-commerce service.

## 9. Final Deliverables

- Functional AI customer support application.
- FastAPI backend.
- RAG knowledge retrieval.
- ShopEase knowledge base.
- Customer chat interface.
- Source references.
- Conversation history.
- Escalation workflow.
- Automated API tests.
- RAG evaluation dataset.
- Evaluation reports.
- GitHub Actions workflow.
- Technical documentation.
- Screenshots and execution evidence.

## 10. Completion Criteria

The project is considered complete when:

- The application can be started locally.
- A customer can submit a question.
- The system retrieves relevant knowledge.
- The AI generates a grounded answer.
- Relevant source references are returned.
- Unsupported questions are handled correctly.
- Conversation history works.
- Escalation requests are handled correctly.
- Automated tests pass.
- Documentation describes the actual implementation.

## Project Principle

Build a functional application first, test it systematically,
document the results, and verify every major feature.
