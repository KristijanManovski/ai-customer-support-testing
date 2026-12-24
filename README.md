# ShopEase - AI Customer Support RAG Application & QA Evaluation

## Project Overview

ShopEase is a fictional e-commerce customer support application powered by a local Large Language Model (LLM) and Retrieval-Augmented Generation (RAG).

The application retrieves relevant information from an approved knowledge base and uses it to generate customer support responses with source references.

This project combines AI application development with systematic Quality Assurance, including manual testing, API testing, automated regression testing, RAG evaluation, groundedness assessment, and hallucination testing.

It was developed as a practical QA and AI testing portfolio project.

## Key Features

- AI-powered customer support chat interface.
- Retrieval-Augmented Generation (RAG) pipeline.
- Knowledge base document loading and text chunking.
- Custom TF-IDF-style relevance scoring, synonym expansion, and phrase matching.
- Source references included in generated answers.
- Local LLM integration through Ollama.
- PostgreSQL persistence for customer messages and AI responses.
- Handling of unsupported and out-of-scope questions.
- API request validation and error handling.
- Automated AI evaluation datasets and reports.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and evaluation logic |
| FastAPI | Backend API |
| Pydantic | Request validation |
| Ollama | Local LLM runtime |
| Qwen2.5:7b | Language model |
| PostgreSQL | Persistent conversation records |
| SQLAlchemy | Database integration |
| pytest | Automated testing |
| HTTPX | API testing |
| HTML, CSS, JavaScript | Chat interface |
| Git / GitHub | Version control |

## Application Architecture

The application follows a Retrieval-Augmented Generation workflow:

1. A customer submits a question through the chat interface.
2. FastAPI receives and validates the request.
3. The retrieval component searches the ShopEase knowledge base.
4. Relevant document chunks are selected using TF-IDF-style scoring, synonym expansion, and phrase matching.
5. Retrieved context is provided to the local Qwen2.5:7b model through Ollama.
6. The model generates a response using the available context.
7. The response and source references are returned to the customer.
8. The user message and assistant response are stored in PostgreSQL.

## Quality Assurance & Testing

Testing was performed at multiple levels to evaluate application functionality, reliability, API behavior, and AI response quality.

### Manual QA Testing

The manual testing phase included:

- Test strategy and test planning.
- Test case design.
- Functional and negative testing.
- Test data preparation.
- Test execution and result documentation.
- Defect identification and reporting.
- Retesting and regression verification.
- Evidence collection.

### API Testing

API testing covers:

- Request validation.
- HTTP status codes.
- Response structure.
- Chat endpoint functionality.
- Conversation ID handling.
- Error handling.
- Database-related behavior.

Request validation includes:
- Empty messages are rejected.
- Messages longer than 2,000 characters are rejected.
- Messages containing up to 2,000 characters are accepted.

### Automated Testing

Automated tests are implemented using pytest and HTTPX.

Coverage includes:

- API functionality.
- Database integration.
- Retrieval behavior.
- LLM error handling.
- Performance checks.
- Hallucination resistance.
- Retrieval evaluation.
- Answer quality evaluation.
- Groundedness evaluation.

## AI Evaluation Framework

The project includes separate evaluation components for different aspects of RAG quality.

### 1. Retrieval Evaluation

Measures whether relevant knowledge base documents are retrieved.

Metrics:

- Precision@K
- Recall@K
- Mean Reciprocal Rank (MRR)

### 2. Answer Quality Evaluation

Evaluates predefined answer requirements, including factual keywords, relevance, and handling of unsupported information.

### 3. Groundedness Evaluation

Checks whether predefined supporting facts exist in the expected knowledge base sources and whether generated answers match predefined acceptable response patterns.

It also checks for predefined unsupported claims.

### 4. Hallucination Testing

Tests whether the AI generates unsupported information related to:

- Product prices.
- Discounts.
- Stock availability.
- Product specifications.
- Company policies.
- Personal order information.
- Delivery guarantees.
- Payment methods.

**Evaluation limitations:** These evaluation components use predefined datasets, keyword checks, and exact or partial text matching. They do not provide complete semantic verification or guarantee detection of every possible hallucination. A passing result does not independently prove that every generated statement is factually correct.

## Test Execution Results

### Automated Test Suite

Latest full test suite execution:

| Result | Count |
|---|---:|
| Total tests | 79 |
| Passed | 79 |
| Failed | 0 |
| Warnings | 1 |

The test suite reported one Starlette deprecation warning related to the current HTTPX test client integration.

### AI Evaluation Results

| Evaluation Component | Result |
|---|---:|
| Basic RAG Evaluation | 6/6 PASS |
| Retrieval Evaluation | 4 evaluated, 2 skipped |
| Answer Quality Evaluation | 8/8 PASS |
| Groundedness Evaluation | 8/8 PASS |
| Groundedness Unit Tests | 9/9 PASS |
| Hallucination Tests | 8/8 PASS |

### Retrieval Evaluation Metrics

Average results across the four evaluated cases:

| Metric | Result |
|---|---:|
| Precision@3 | 0.5833 |
| Recall@3 | 1.0000 |
| Mean Reciprocal Rank | 1.0000 |

Two retrieval evaluation cases were skipped because they were not included in the evaluated subset.

## Performance Testing

Performance testing was conducted using local warm-run measurements.

- 15 measurements across 5 questions.
- Average observed response time: approximately 2.76 seconds.
- Fastest observed response: 2.38 seconds.
- Slowest observed response: 3.48 seconds.

These measurements exclude cold-start time and are specific to the local test environment.

## Project Structure

```text
ai-customer-support-testing/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── llm.py
│   ├── retrieval.py
│   ├── rag_service.py
│   ├── document_loader.py
│   ├── database.py
│   └── models.py
├── evaluation/
│   ├── reports/
│   ├── evaluation_dataset.json
│   ├── evaluator.py
│   ├── retrieval_evaluator.py
│   ├── answer_quality_dataset.json
│   ├── answer_quality_evaluator.py
│   ├── groundedness_dataset.json
│   └── groundedness_evaluator.py
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── knowledge_base/
│   ├── company_information.md
│   ├── faq.md
│   ├── order_information.md
│   └── product_information.md
├── tests/
│   ├── test-data/
│   │   └── hallucination_test_cases.json
│   ├── test_api.py
│   ├── test_database.py
│   ├── test_llm.py
│   ├── test_retrieval.py
│   ├── test_performance.py
│   ├── test_hallucination.py
│   ├── test_retrieval_evaluation.py
│   ├── test_answer_quality_evaluation.py
│   └── test_groundedness_evaluation.py
├── performance/
│   └── performance_report.json
├── test-documentation/
├── test-data/
├── execution/
├── defects/
├── evidence/
├── reports/
├── PROJECT_SPEC.md
├── performance_check.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup and Execution

### Prerequisites

- Python
- PostgreSQL
- Ollama
- Qwen2.5:7b model

### 1. Clone the Repository

```bash
git clone https://github.com/KristijanManovski/ai-customer-support-testing.git
cd ai-customer-support-testing
```

### 2. Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create the database:

```sql
CREATE DATABASE shopease_db;
```

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and configure the PostgreSQL connection string using your local database credentials:

```text
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/shopease_db
```

Replace `YOUR_PASSWORD` with your local PostgreSQL password.

The `.env` file contains local credentials and must not be committed to Git.

### 5. Configure the Local LLM

Make sure Ollama is installed and running.

Download the required model:

```bash
ollama pull qwen2.5:7b
```

### 6. Start the Application

```bash
uvicorn app.main:app --reload
```

The API is available at:

`http://127.0.0.1:8000`

FastAPI interactive documentation:

`http://127.0.0.1:8000/docs`

### 7. Run the Automated Tests

```bash
python -m pytest
```

## Project Limitations

- ShopEase is a fictional e-commerce company.
- No real customer accounts, orders, or payment systems are connected.
- Conversation records are stored in PostgreSQL, but retrieving previous conversations through the application is not implemented.
- Automated human support escalation is not implemented. The application instructs customers to contact official ShopEase support when necessary.
- Product prices and live stock availability are not connected to a real inventory system.
- The local LLM's responses may vary between executions.
- Evaluation relies on predefined datasets and rule-based checks.
- This is an educational portfolio project, not a production e-commerce service.

## Project Deliverables

- Functional AI customer support application.
- FastAPI backend and chat interface.
- RAG retrieval pipeline.
- ShopEase knowledge base.
- PostgreSQL conversation persistence.
- Manual QA documentation and evidence.
- Automated API and regression tests.
- AI evaluation datasets and reports.
- Performance testing results.
- GitHub repository with project documentation.

## Project Status

**Core application implementation and QA evaluation completed.**

The latest full automated test execution completed with 79 passed tests and 0 failures.

The project demonstrates practical experience in manual QA, API testing, automated testing, Python-based test development, RAG evaluation, groundedness assessment, and AI response quality testing.