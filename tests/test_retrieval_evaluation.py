
import pytest

from evaluation.retrieval_evaluator import (
    calculate_retrieval_metrics,
    get_unique_sources
)


def test_retrieval_metrics_perfect_results():
    retrieved = [
        "faq.md",
        "company_information.md"
    ]

    expected = [
        "faq.md",
        "company_information.md"
    ]

    result = calculate_retrieval_metrics(
        retrieved,
        expected,
        top_k=2
    )

    assert result["precision_at_k"] == 1.0
    assert result["recall_at_k"] == 1.0
    assert result["mrr"] == 1.0


def test_retrieval_metrics_partial_precision():
    retrieved = [
        "faq.md",
        "product_information.md",
        "company_information.md"
    ]

    expected = [
        "faq.md",
        "company_information.md"
    ]

    result = calculate_retrieval_metrics(
        retrieved,
        expected,
        top_k=3
    )

    assert result["precision_at_k"] == 0.6667
    assert result["recall_at_k"] == 1.0
    assert result["mrr"] == 1.0


def test_retrieval_metrics_partial_recall():
    retrieved = [
        "faq.md",
        "product_information.md"
    ]

    expected = [
        "faq.md",
        "company_information.md"
    ]

    result = calculate_retrieval_metrics(
        retrieved,
        expected,
        top_k=2
    )

    assert result["precision_at_k"] == 0.5
    assert result["recall_at_k"] == 0.5
    assert result["mrr"] == 1.0


def test_retrieval_metrics_relevant_document_at_second_rank():
    retrieved = [
        "product_information.md",
        "faq.md"
    ]

    expected = [
        "faq.md"
    ]

    result = calculate_retrieval_metrics(
        retrieved,
        expected,
        top_k=2
    )

    assert result["precision_at_k"] == 0.5
    assert result["recall_at_k"] == 1.0
    assert result["mrr"] == 0.5


def test_retrieval_metrics_no_relevant_documents():
    retrieved = [
        "product_information.md"
    ]

    expected = [
        "faq.md"
    ]

    result = calculate_retrieval_metrics(
        retrieved,
        expected,
        top_k=1
    )

    assert result["precision_at_k"] == 0.0
    assert result["recall_at_k"] == 0.0
    assert result["mrr"] == 0.0


def test_retrieval_metrics_rejects_invalid_top_k():
    with pytest.raises(ValueError):
        calculate_retrieval_metrics(
            ["faq.md"],
            ["faq.md"],
            top_k=0
        )


def test_retrieval_metrics_rejects_empty_expected_sources():
    with pytest.raises(ValueError):
        calculate_retrieval_metrics(
            ["faq.md"],
            [],
            top_k=3
        )


def test_get_unique_sources_removes_duplicates():
    chunks = [
        {"source": "faq.md"},
        {"source": "faq.md"},
        {"source": "company_information.md"},
        {"source": "faq.md"}
    ]

    result = get_unique_sources(chunks)

    assert result == [
        "faq.md",
        "company_information.md"
    ]
