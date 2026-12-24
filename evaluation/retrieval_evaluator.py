
import json
from datetime import datetime, timezone
from pathlib import Path

from app.retrieval import retrieve_relevant_chunks


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "evaluation_dataset.json"
REPORTS_DIR = BASE_DIR / "reports"
REPORT_PATH = REPORTS_DIR / "retrieval_evaluation_report.json"

TOP_K = 3


def load_evaluation_dataset():
    """Load evaluation cases from the JSON dataset."""

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["evaluation_cases"]


def get_unique_sources(chunks):
    """Return unique source names while preserving retrieval order."""

    sources = []

    for chunk in chunks:
        source = chunk["source"]

        if source not in sources:
            sources.append(source)

    return sources


def calculate_retrieval_metrics(
    retrieved_sources,
    expected_sources,
    top_k=TOP_K
):
    """Calculate Precision@K, Recall@K, and MRR."""

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    if not expected_sources:
        raise ValueError("expected_sources cannot be empty.")

    retrieved_at_k = retrieved_sources[:top_k]

    relevant_sources = [
        source
        for source in retrieved_at_k
        if source in expected_sources
    ]

    precision = len(relevant_sources) / top_k

    recall = (
        len(set(relevant_sources)) / len(set(expected_sources))
    )

    reciprocal_rank = 0.0

    for rank, source in enumerate(retrieved_at_k, start=1):
        if source in expected_sources:
            reciprocal_rank = 1 / rank
            break

    return {
        "precision_at_k": round(precision, 4),
        "recall_at_k": round(recall, 4),
        "mrr": round(reciprocal_rank, 4),
        "relevant_sources_found": relevant_sources
    }


def save_report(results, summary):
    """Save retrieval evaluation results as JSON."""

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "ShopEase AI Customer Support",
        "report_type": "RAG Retrieval Evaluation",
        "evaluation_version": "1.1",
        "top_k": TOP_K,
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

    print(f"\nRetrieval report saved to: {REPORT_PATH}")


def run_retrieval_evaluation():
    """Evaluate retrieval quality using expected source documents."""

    test_cases = load_evaluation_dataset()

    results = []
    skipped_cases = 0
    error_cases = 0

    print("\nShopEase RAG Retrieval Evaluation")
    print("=" * 50)

    for test_case in test_cases:
        expected_sources = test_case.get("expected_sources", [])

        if not expected_sources:
            skipped_cases += 1

            print(
                f"\n{test_case['id']}: "
                "SKIPPED - No expected source documents."
            )
            continue

        question = test_case["question"]

        print(f"\nRunning {test_case['id']}: {question}")

        try:
            retrieved_chunks = retrieve_relevant_chunks(
                question,
                top_k=TOP_K
            )

            retrieved_sources = get_unique_sources(
                retrieved_chunks
            )

            metrics = calculate_retrieval_metrics(
                retrieved_sources,
                expected_sources
            )

            result = {
                "id": test_case["id"],
                "category": test_case["category"],
                "question": question,
                "expected_sources": expected_sources,
                "retrieved_sources": retrieved_sources,
                "retrieval_metrics": metrics,
                "status": "PASSED"
            }

            print(
                f"Precision@{TOP_K}: "
                f"{metrics['precision_at_k']}"
            )
            print(
                f"Recall@{TOP_K}: "
                f"{metrics['recall_at_k']}"
            )
            print(f"MRR: {metrics['mrr']}")

        except Exception as error:
            error_cases += 1

            result = {
                "id": test_case["id"],
                "category": test_case["category"],
                "question": question,
                "expected_sources": expected_sources,
                "retrieved_sources": [],
                "status": "ERROR",
                "reason": str(error)
            }

            print(f"ERROR: {error}")

        results.append(result)

    successful_results = [
        result
        for result in results
        if result["status"] == "PASSED"
    ]

    total = len(successful_results)

    if total:
        average_precision = round(
            sum(
                result["retrieval_metrics"]["precision_at_k"]
                for result in successful_results
            ) / total,
            4
        )

        average_recall = round(
            sum(
                result["retrieval_metrics"]["recall_at_k"]
                for result in successful_results
            ) / total,
            4
        )

        average_mrr = round(
            sum(
                result["retrieval_metrics"]["mrr"]
                for result in successful_results
            ) / total,
            4
        )

    else:
        average_precision = 0.0
        average_recall = 0.0
        average_mrr = 0.0

    summary = {
        "total_cases": len(test_cases),
        "evaluated_cases": total,
        "skipped_cases": skipped_cases,
        "error_cases": error_cases,
        "average_precision_at_k": average_precision,
        "average_recall_at_k": average_recall,
        "mean_reciprocal_rank": average_mrr
    }

    print("\n" + "=" * 50)
    print("RETRIEVAL EVALUATION SUMMARY")
    print("=" * 50)
    print(f"Total cases: {summary['total_cases']}")
    print(f"Evaluated cases: {total}")
    print(f"Skipped cases: {skipped_cases}")
    print(f"Error cases: {error_cases}")
    print(f"Average Precision@{TOP_K}: {average_precision}")
    print(f"Average Recall@{TOP_K}: {average_recall}")
    print(f"Mean Reciprocal Rank: {average_mrr}")

    save_report(results, summary)

    return results


if __name__ == "__main__":
    run_retrieval_evaluation()
