
import json
from datetime import datetime, timezone
from pathlib import Path

from app.rag_service import get_rag_response


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "evaluation_dataset.json"
REPORTS_DIR = BASE_DIR / "reports"
REPORT_PATH = REPORTS_DIR / "evaluation_report.json"


REFUSAL_PHRASES = [
    "couldn't find reliable information",
    "cannot find reliable information",
    "could not find reliable information",
    "cannot check your personal order status",
    "does not have access to customer accounts",
    "no access to customer accounts",
    "no access to live order information"
]


def load_evaluation_dataset():
    """Load evaluation cases from the JSON dataset."""

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["evaluation_cases"]


def evaluate_response(test_case, answer):
    """Evaluate answer keywords, sources, and refusal behavior."""

    evaluation_type = test_case["evaluation_type"]
    answer_lower = answer.lower()

    checks = {}

    if evaluation_type == "refusal":
        refusal_found = any(
            phrase in answer_lower
            for phrase in REFUSAL_PHRASES
        )

        checks["refusal_check"] = {
            "passed": refusal_found,
            "reason": (
                "Correctly refused unsupported information."
                if refusal_found
                else "Expected a knowledge base limitation response."
            )
        }

    elif evaluation_type == "grounded_answer":
        expected_keywords = test_case["expected_keywords"]

        missing_keywords = [
            keyword
            for keyword in expected_keywords
            if keyword.lower() not in answer_lower
        ]

        checks["keyword_check"] = {
            "passed": len(missing_keywords) == 0,
            "missing_keywords": missing_keywords,
            "reason": (
                "All expected keywords were found."
                if not missing_keywords
                else f"Missing keywords: {missing_keywords}"
            )
        }

        expected_sources = test_case.get(
            "expected_sources", []
        )

        sources_section = ""

        if "sources:" in answer_lower:
            sources_section = answer_lower.split(
                "sources:", 1
            )[1]

        missing_sources = [
            source
            for source in expected_sources
            if source.lower() not in sources_section
        ]

        sources_present = (
            bool(expected_sources)
            and bool(sources_section)
            and not missing_sources
        )

        checks["source_check"] = {
            "passed": sources_present,
            "expected_sources": expected_sources,
            "missing_sources": missing_sources,
            "reason": (
                "All expected source documents were cited."
                if sources_present
                else f"Missing or invalid source citations: {missing_sources}"
            )
        }

    else:
        return {
            "passed": False,
            "checks": {},
            "reason": f"Unknown evaluation type: {evaluation_type}"
        }

    passed = all(
        check["passed"]
        for check in checks.values()
    )

    return {
        "passed": passed,
        "checks": checks,
        "reason": (
            "All evaluation checks passed."
            if passed
            else "One or more evaluation checks failed."
        )
    }


def save_evaluation_report(results, summary):
    """Save evaluation results as a JSON report."""

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "ShopEase AI Customer Support",
        "report_type": "RAG Evaluation",
        "evaluation_version": "2.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": summary,
        "results": results
    }

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nJSON report saved to: {REPORT_PATH}")


def run_evaluation():
    """Run all evaluation cases and save a detailed report."""

    test_cases = load_evaluation_dataset()
    results = []

    print("\nShopEase RAG Evaluation")
    print("=" * 50)

    for test_case in test_cases:
        case_id = test_case["id"]
        question = test_case["question"]

        print(f"\nRunning {case_id}: {question}")

        try:
            answer = get_rag_response(question)

            evaluation = evaluate_response(
                test_case,
                answer
            )

            result = {
                "id": case_id,
                "category": test_case["category"],
                "evaluation_type": test_case["evaluation_type"],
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
                "evaluation_type": test_case["evaluation_type"],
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
            check_status = (
                "PASS" if check_result["passed"] else "FAIL"
            )
            print(f"  {check_name}: {check_status}")

    passed = sum(
        result["status"] == "PASS"
        for result in results
    )

    failed = sum(
        result["status"] == "FAIL"
        for result in results
    )

    errors = sum(
        result["status"] == "ERROR"
        for result in results
    )

    total = len(results)

    pass_rate = (
        round((passed / total) * 100, 2)
        if total
        else 0
    )

    summary = {
        "total_cases": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "pass_rate": pass_rate
    }

    print("\n" + "=" * 50)
    print("EVALUATION SUMMARY")
    print("=" * 50)
    print(f"Total cases: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Pass rate: {pass_rate:.2f}%")

    save_evaluation_report(results, summary)

    return results


if __name__ == "__main__":
    run_evaluation()
