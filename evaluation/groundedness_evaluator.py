
import json
from datetime import datetime, timezone
from pathlib import Path

from app.document_loader import load_and_chunk_documents
from app.rag_service import get_rag_response


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "groundedness_dataset.json"
REPORTS_DIR = BASE_DIR / "reports"
REPORT_PATH = REPORTS_DIR / "groundedness_evaluation_report.json"


def load_dataset():
    """Load groundedness evaluation cases."""
    with DATASET_PATH.open("r", encoding="utf-8-sig") as file:
        dataset = json.load(file)
    return dataset["evaluation_cases"]


def load_knowledge_base():
    """Load knowledge base documents and combine their text by source."""
    chunks = load_and_chunk_documents()
    documents = {}

    for chunk in chunks:
        source = chunk["source"]
        documents.setdefault(source, [])
        documents[source].append(chunk["text"])

    return {
        source: "\n".join(text_parts)
        for source, text_parts in documents.items()
    }


def check_evidence_exists(test_case, knowledge_base):
    """Verify that expected facts exist in the specified source document."""
    source = test_case["expected_source"]
    source_text = knowledge_base.get(source, "").lower()

    missing_facts = [
        fact
        for fact in test_case["supported_facts"]
        if fact.lower() not in source_text
    ]

    return {
        "passed": not missing_facts,
        "source": source,
        "missing_facts": missing_facts,
        "reason": (
            "All expected facts were found in the source document."
            if not missing_facts
            else f"Expected facts missing from source: {missing_facts}"
        )
    }


def check_answer_groundedness(answer, test_case):
    """Check accepted answer patterns and predefined unsupported claims."""
    answer_lower = answer.lower()

    pattern_groups = test_case["answer_patterns"]

    missing_pattern_groups = []

    for group_index, alternatives in enumerate(pattern_groups, start=1):
        if not any(
            pattern.lower() in answer_lower
            for pattern in alternatives
        ):
            missing_pattern_groups.append({
                "group": group_index,
                "accepted_patterns": alternatives
            })

    unsupported_claims_found = [
        claim
        for claim in test_case["unsupported_claims"]
        if claim.lower() in answer_lower
    ]

    passed = (
        not missing_pattern_groups
        and not unsupported_claims_found
    )

    return {
        "passed": passed,
        "missing_pattern_groups": missing_pattern_groups,
        "unsupported_claims_found": unsupported_claims_found,
        "reason": (
            "All expected answer patterns were matched and no predefined unsupported claims were detected."
            if passed
            else "The answer failed one or more groundedness checks."
        )
    }


def evaluate_response(test_case, answer, knowledge_base):
    """Run source evidence and answer groundedness checks."""
    evidence_check = check_evidence_exists(test_case, knowledge_base)
    answer_check = check_answer_groundedness(answer, test_case)

    checks = {
        "source_evidence_check": evidence_check,
        "answer_groundedness_check": answer_check
    }

    passed = all(check["passed"] for check in checks.values())

    return {
        "passed": passed,
        "checks": checks,
        "reason": (
            "All groundedness checks passed."
            if passed
            else "One or more groundedness checks failed."
        )
    }


def save_report(results, summary):
    """Save groundedness evaluation report."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "ShopEase AI Customer Support",
        "report_type": "RAG Groundedness Evaluation",
        "evaluation_version": "2.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "evaluation_scope": [
            "Knowledge base source evidence verification",
            "Alternative expected answer pattern matching",
            "Detection of predefined unsupported claims"
        ],
        "limitations": [
            "Source evidence checks use exact case-insensitive substring matching.",
            "Answer pattern checks use predefined exact substring alternatives.",
            "The evaluator only detects unsupported claims explicitly listed in the dataset.",
            "Passing checks does not prove that the entire answer is semantically grounded.",
            "The evaluator does not independently verify every generated statement."
        ],
        "summary": summary,
        "results": results
    }

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(f"\nJSON report saved to: {REPORT_PATH}")


def run_evaluation():
    """Run groundedness evaluation against live RAG responses."""
    test_cases = load_dataset()
    knowledge_base = load_knowledge_base()

    results = []

    print("\nShopEase RAG Groundedness Evaluation")
    print("=" * 55)

    for test_case in test_cases:
        case_id = test_case["id"]
        question = test_case["question"]

        print(f"\nRunning {case_id}: {question}")

        try:
            answer = get_rag_response(question)

            evaluation = evaluate_response(
                test_case,
                answer,
                knowledge_base
            )

            result = {
                "id": case_id,
                "category": test_case["category"],
                "question": question,
                "answer": answer,
                "status": "PASS" if evaluation["passed"] else "FAIL",
                "reason": evaluation["reason"],
                "checks": evaluation["checks"]
            }

        except Exception as error:
            result = {
                "id": case_id,
                "category": test_case["category"],
                "question": question,
                "answer": "",
                "status": "ERROR",
                "reason": str(error),
                "checks": {}
            }

        results.append(result)

        print(f"Status: {result['status']}")
        print(f"Reason: {result['reason']}")

        for check_name, check_result in result["checks"].items():
            status = "PASS" if check_result["passed"] else "FAIL"
            print(f"  {check_name}: {status}")

    total = len(results)
    passed = sum(result["status"] == "PASS" for result in results)
    failed = sum(result["status"] == "FAIL" for result in results)
    errors = sum(result["status"] == "ERROR" for result in results)

    summary = {
        "total_cases": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "pass_rate": round((passed / total) * 100, 2) if total else 0
    }

    print("\n" + "=" * 55)
    print("GROUNDEDNESS EVALUATION SUMMARY")
    print("=" * 55)
    print(f"Total cases: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Pass rate: {summary['pass_rate']:.2f}%")

    save_report(results, summary)

    return results


if __name__ == "__main__":
    run_evaluation()
