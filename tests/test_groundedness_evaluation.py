
import pytest

from evaluation.groundedness_evaluator import (
    check_evidence_exists,
    check_answer_groundedness,
    evaluate_response
)


@pytest.fixture
def test_case():
    return {
        "id": "GROUND-TEST-001",
        "expected_source": "faq.md",
        "supported_facts": [
            "standard shipping",
            "3-5 business days"
        ],
        "answer_patterns": [
            [
                "standard shipping",
                "standard delivery"
            ],
            [
                "3-5 business days",
                "3 to 5 business days"
            ]
        ],
        "unsupported_claims": [
            "same-day delivery",
            "guaranteed next-day delivery"
        ]
    }


def test_source_evidence_passes_when_all_facts_exist(test_case):
    knowledge_base = {
        "faq.md": (
            "Standard shipping takes 3-5 business days."
        )
    }

    result = check_evidence_exists(test_case, knowledge_base)

    assert result["passed"] is True
    assert result["missing_facts"] == []


def test_source_evidence_fails_when_fact_is_missing(test_case):
    knowledge_base = {
        "faq.md": "Standard shipping takes several days."
    }

    result = check_evidence_exists(test_case, knowledge_base)

    assert result["passed"] is False
    assert "3-5 business days" in result["missing_facts"]


def test_source_evidence_fails_when_source_is_missing(test_case):
    knowledge_base = {
        "company_information.md": "ShopEase is an online store."
    }

    result = check_evidence_exists(test_case, knowledge_base)

    assert result["passed"] is False
    assert result["source"] == "faq.md"


def test_answer_passes_with_expected_patterns(test_case):
    answer = (
        "Standard shipping usually takes 3-5 business days."
    )

    result = check_answer_groundedness(answer, test_case)

    assert result["passed"] is True
    assert result["missing_pattern_groups"] == []
    assert result["unsupported_claims_found"] == []


def test_answer_passes_with_alternative_patterns(test_case):
    answer = (
        "Standard delivery takes 3 to 5 business days."
    )

    result = check_answer_groundedness(answer, test_case)

    assert result["passed"] is True


def test_answer_fails_when_expected_pattern_is_missing(test_case):
    answer = "Standard shipping is available."

    result = check_answer_groundedness(answer, test_case)

    assert result["passed"] is False
    assert len(result["missing_pattern_groups"]) == 1


def test_answer_fails_when_unsupported_claim_is_detected(test_case):
    answer = (
        "Standard shipping takes 3-5 business days. "
        "Same-day delivery is also guaranteed."
    )

    result = check_answer_groundedness(answer, test_case)

    assert result["passed"] is False
    assert "same-day delivery" in result["unsupported_claims_found"]


def test_evaluate_response_requires_both_checks_to_pass(test_case):
    answer = "Standard shipping takes 3-5 business days."

    knowledge_base = {
        "faq.md": "Standard shipping takes 3-5 business days."
    }

    result = evaluate_response(
        test_case,
        answer,
        knowledge_base
    )

    assert result["passed"] is True
    assert result["checks"]["source_evidence_check"]["passed"] is True
    assert result["checks"]["answer_groundedness_check"]["passed"] is True


def test_evaluate_response_fails_if_source_evidence_fails(test_case):
    answer = "Standard shipping takes 3-5 business days."

    knowledge_base = {
        "faq.md": "Standard shipping information is available."
    }

    result = evaluate_response(
        test_case,
        answer,
        knowledge_base
    )

    assert result["passed"] is False
    assert result["checks"]["source_evidence_check"]["passed"] is False
    assert result["checks"]["answer_groundedness_check"]["passed"] is True
