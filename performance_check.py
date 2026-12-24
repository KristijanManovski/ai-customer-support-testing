
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from app.rag_service import get_rag_response


QUESTIONS = [
    "How long do refunds take?",
    "What payment methods does ShopEase accept?",
    "How long does standard shipping take?",
    "What products does ShopEase sell?",
    "What is the return policy?"
]

REPETITIONS = 3

REPORT_DIR = Path(__file__).resolve().parent / "performance"
REPORT_PATH = REPORT_DIR / "performance_report.json"


def run_performance_test():
    results = []

    print("Warming up the AI model...")
    get_rag_response("How long do refunds take?")
    print("Warm-up completed.\n")

    for question in QUESTIONS:
        question_times = []

        print(f"Question: {question}")

        for run in range(1, REPETITIONS + 1):
            start = time.perf_counter()

            answer = get_rag_response(question)

            elapsed = time.perf_counter() - start
            question_times.append(elapsed)

            results.append({
                "question": question,
                "run": run,
                "response_time_seconds": round(elapsed, 2),
                "answer_received": bool(answer.strip())
            })

            print(f"  Run {run}: {elapsed:.2f} seconds")

        average = sum(question_times) / len(question_times)
        print(f"  Average: {average:.2f} seconds\n")

    response_times = [
        result["response_time_seconds"]
        for result in results
    ]

    report = {
        "project": "ShopEase AI Customer Support",
        "test_type": "RAG Performance Testing",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_questions": len(QUESTIONS),
        "repetitions_per_question": REPETITIONS,
        "total_measurements": len(results),
        "average_response_time_seconds": round(
            sum(response_times) / len(response_times), 2
        ),
        "fastest_response_seconds": min(response_times),
        "slowest_response_seconds": max(response_times),
        "all_responses_received": all(
            result["answer_received"] for result in results
        ),
        "results": results
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    REPORT_PATH.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("Performance Summary")
    print("-------------------")
    print(f"Total measurements: {len(results)}")
    print(
        "Average response time:",
        report["average_response_time_seconds"],
        "seconds"
    )
    print(
        "Fastest response:",
        report["fastest_response_seconds"],
        "seconds"
    )
    print(
        "Slowest response:",
        report["slowest_response_seconds"],
        "seconds"
    )
    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    run_performance_test()
