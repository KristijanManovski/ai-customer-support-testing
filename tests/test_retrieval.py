
import pytest

from app.retrieval import retrieve_relevant_chunks


def test_retrieval_finds_refund_information():
    results = retrieve_relevant_chunks(
        "How long do refunds take?"
    )

    assert len(results) > 0
    assert any(
        "refund" in result["text"].lower()
        for result in results
    )


def test_retrieval_finds_shipping_information():
    results = retrieve_relevant_chunks(
        "How long does shipping take?"
    )

    assert len(results) > 0
    assert any(
        "3–5 business days" in result["text"]
        for result in results
    )


def test_retrieval_finds_payment_information():
    results = retrieve_relevant_chunks(
        "Which payment methods are accepted?"
    )

    assert len(results) > 0
    assert any(
        "paypal" in result["text"].lower()
        for result in results
    )


def test_retrieval_handles_synonyms():
    results = retrieve_relevant_chunks(
        "How can I get my money back?"
    )

    assert len(results) > 0
    assert any(
        "refund" in result["text"].lower()
        for result in results
    )


def test_retrieval_returns_empty_for_unrelated_query():
    results = retrieve_relevant_chunks(
        "How does photosynthesis work?"
    )

    assert results == []


def test_retrieval_respects_top_k():
    results = retrieve_relevant_chunks(
        "ShopEase products and shipping information",
        top_k=2
    )

    assert len(results) <= 2


def test_retrieval_rejects_invalid_top_k():
    with pytest.raises(ValueError):
        retrieve_relevant_chunks(
            "refund information",
            top_k=0
        )


# Day 12 - Edge Case Tests


def test_retrieval_handles_empty_query():
    assert retrieve_relevant_chunks("") == []


def test_retrieval_handles_whitespace_query():
    assert retrieve_relevant_chunks("     ") == []


def test_retrieval_handles_special_characters():
    results = retrieve_relevant_chunks(
        "!!! refund @#$%^&*()"
    )

    assert len(results) > 0
    assert any(
        "refund" in result["text"].lower()
        for result in results
    )


def test_retrieval_handles_repeated_words():
    results = retrieve_relevant_chunks(
        "refund refund refund refund"
    )

    assert len(results) > 0
    assert any(
        "refund" in result["text"].lower()
        for result in results
    )


def test_retrieval_handles_long_query():
    long_query = (
        "customer support shipping delivery payment "
        "products information " * 100
        + "refund"
    )

    results = retrieve_relevant_chunks(long_query)

    assert len(results) > 0


def test_retrieval_rejects_negative_top_k():
    with pytest.raises(ValueError):
        retrieve_relevant_chunks(
            "refund information",
            top_k=-1
        )
