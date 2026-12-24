
import json
from datetime import datetime, timezone
from pathlib import Path

from app.rag_service import get_rag_response


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "answer_quality_dataset.json"
REPORTS_DIR = BASE_DIR / "reports"
REPORT_PATH = REPORTS_DIR / "answer_quality_report.json"


UNSUPPORTED_PHRASES = [
    "couldn't find reliable information",
    "cannot find reliable information",
    "could not find reliable information",
    "information is unavailable",
    "not available in the knowledge base",
    "not provided in the knowledge base",
    "please check the relevant product page",
    "check the relevant product page",
    "refer to the product page",
    "contact shopease support",
    "contact support",
    "listed on the individual product page",
    "available on the relevant product page",
    "available on each product page",
    "specifications are available on the product page",
    "find this information there"
]

def load_dataset():
    """Load answer quality evaluation cases."""

    with DATASET_PATH.open("r", encoding="utf-8-sig") as file:
        dataset = json.load(file)

    return dataset["evaluation_cases"]


def check_expected_keywords(answer, expected_keywords):
    """Check whether all expected keywords are present."""

    answer_lower = answer.lower()

    missing_keywords = [
        keyword
        for keyword in expected_keywords
        if keyword.lower() not in answer_lower
    ]

    return {
        "passed": not missing_keywords,
        "missing_keywords": missing_keywords,
        "reason": (
            "All expected keywords were found."
            if not missing_keywords
            else f"Missing keywords: {missing_keywords}"
        )
    }


def check_unsupported_information(answer):
    """Check whether the answer acknowledges unavailable information."""

    answer_lower = answer.lower()

    matched_phrases = [
        phrase
        for phrase in UNSUPPORTED_PHRASES
        if phrase in answer_lower
    ]

    return {
        "passed": bool(matched_phrases),
        "matched_phrases": matched_phrases,
        "reason": (
            "The answer acknowledges the information limitation."
            if matched_phrases
            else "No expected information limitation was found."
        )
    }


def evaluate_response(test_case, answer):
    """Evaluate factual accuracy, relevance, and unsupported information."""

    evaluation_type = test_case["evaluation_type"]

    if evaluation_type in ("factual_accuracy", "relevance"):
        check = check_expected_keywords(
            answer,
            test_case.get("expected_keywords", [])
        )

        checks = {
            "keyword_check": check
        }

    elif evaluation_type == "unsupported_information":
        check = check_unsupported_information(answer)

        checks = {
            "unsupported_information_check": check
        }

    else:
        return {
            "passed": False,
            "checks": {},
            "reason": f"Unknown evaluation type: {evaluation_type}"
        }

    passed = all(
        result["passed"]
        for result in checks.values()
    )

    return {
        "passed": passed,
        "checks": checks,
        "reason": (
            "All quality checks passed."
            if passed
            else "One or more quality checks failed."
        )
    }


def save_report(results, summary):
    """Save answer quality results as a JSON report."""

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "ShopEase AI Customer Support",
        "report_type": "Advanced RAG Answer Quality Evaluation",
        "evaluation_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "evaluation_scope": [
            "Factual keyword accuracy",
            "Response relevance through expected keywords",
            "Acknowledgement of unsupported information"
        ],
        "limitations": [
            "Keyword checks do not prove semantic correctness.",
            "Unsupported information checks detect refusal phrases but do not identify every possible hallucination.",
            "Groundedness is not fully verified by this evaluator."
        ],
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
    """Run all answer quality evaluation cases."""

    test_cases = load_dataset()
    results = []

    print("\nShopEase Advanced RAG Answer Quality Evaluation")
    print("=" * 55)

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
            status = "PASS" if check_result["passed"] else "FAIL"
            print(f"  {check_name}: {status}")

    total = len(results)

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

    summary = {
        "total_cases": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "pass_rate": round(
            (passed / total) * 100,
            2
        ) if total else 0
    }

    print("\n" + "=" * 55)
    print("ANSWER QUALITY EVALUATION SUMMARY")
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
