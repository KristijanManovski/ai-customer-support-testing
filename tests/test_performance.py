
import json
from pathlib import Path

import pytest


REPORT_PATH = (
    Path(__file__).resolve().parent.parent
    / "performance"
    / "performance_report.json"
)


@pytest.fixture
def performance_report():
    """Load the generated performance report."""

    assert REPORT_PATH.exists(), (
        "Performance report does not exist. "
        "Run performance_check.py first."
    )

    with REPORT_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def test_performance_report_exists():
    """Verify that the performance report exists."""

    assert REPORT_PATH.exists()


def test_performance_report_contains_correct_project(performance_report):
    """Verify the project name and test type."""

    assert performance_report["project"] == (
        "ShopEase AI Customer Support"
    )

    assert performance_report["test_type"] == (
        "RAG Performance Testing"
    )


def test_performance_report_contains_15_measurements(performance_report):
    """Verify that all 15 measurements are recorded."""

    assert performance_report["total_measurements"] == 15
    assert len(performance_report["results"]) == 15


def test_all_responses_were_received(performance_report):
    """Verify that every performance request received an answer."""

    assert performance_report["all_responses_received"] is True

    assert all(
        result["answer_received"]
        for result in performance_report["results"]
    )


def test_response_times_are_positive(performance_report):
    """Verify that all recorded response times are positive."""

    for result in performance_report["results"]:
        assert result["response_time_seconds"] > 0


def test_average_response_time_is_calculated_correctly(
    performance_report
):
    """Verify the average response time calculation."""

    times = [
        result["response_time_seconds"]
        for result in performance_report["results"]
    ]

    expected_average = round(sum(times) / len(times), 2)

    assert performance_report["average_response_time_seconds"] == (
        expected_average
    )


def test_fastest_and_slowest_response_times(performance_report):
    """Verify the fastest and slowest response times."""

    times = [
        result["response_time_seconds"]
        for result in performance_report["results"]
    ]

    assert performance_report["fastest_response_seconds"] == min(times)

    assert performance_report["slowest_response_seconds"] == max(times)


def test_each_question_has_three_measurements(performance_report):
    """Verify that each question was tested three times."""

    questions = {}

    for result in performance_report["results"]:
        question = result["question"]

        questions[question] = questions.get(question, 0) + 1

    assert len(questions) == 5

    assert all(count == 3 for count in questions.values())
