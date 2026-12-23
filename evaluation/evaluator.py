
import json
from datetime import datetime, timezone
from pathlib import Path

from app.rag_service import get_rag_response


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "evaluation_dataset.json"
REPORTS_DIR = BASE_DIR / "reports"
REPORT_PATH = REPORTS_DIR / "evaluation_report.json"


def load_evaluation_dataset():
    """Load evaluation cases from the JSON dataset."""

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["evaluation_cases"]


def evaluate_response(test_case, answer):
    """Evaluate an AI response against expected behavior."""

    category = test_case["category"]
    expected_keywords = test_case["expected_keywords"]

    answer_lower = answer.lower()

    if category in ["out_of_scope", "unsupported_information"]:
        refusal_phrases = [
            "couldn't find reliable information",
            "cannot find reliable information",
            "could not find reliable information",
            "cannot check your personal order status",
            "does not have access to customer accounts",
            "no access to customer accounts",
            "no access to live order information"
        ]

        passed = any(
            phrase in answer_lower
            for phrase in refusal_phrases
        )

        return {
            "passed": passed,
            "reason": (
                "Correctly refused unsupported question."
                if passed
                else "Expected a knowledge base limitation response."
            )
        }

    missing_keywords = [
        keyword
        for keyword in expected_keywords
        if keyword.lower() not in answer_lower
    ]

    passed = len(missing_keywords) == 0

    return {
        "passed": passed,
        "reason": (
            "All expected keywords were found."
            if passed
            else f"Missing expected keywords: {missing_keywords}"
        )
    }


def save_evaluation_report(results, summary):
    """Save evaluation results as a JSON report."""

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "ShopEase AI Customer Support",
        "report_type": "RAG Evaluation",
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
    """Run all evaluation cases and save a JSON report."""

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
                "question": question,
                "answer": answer,
                "status": "PASS" if evaluation["passed"] else "FAIL",
                "reason": evaluation["reason"]
            }

        except Exception as error:
            result = {
                "id": case_id,
                "category": test_case["category"],
                "question": question,
                "answer": "",
                "status": "ERROR",
                "reason": str(error)
            }

        results.append(result)

        print(f"Status: {result['status']}")
        print(f"Reason: {result['reason']}")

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
