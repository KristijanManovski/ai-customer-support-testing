
import pytest

from evaluation.answer_quality_evaluator import (
    check_expected_keywords,
    check_unsupported_information,
    evaluate_response,
)


def test_all_expected_keywords_are_found():
    answer = (
        "Customer support is available Monday to Friday, "
        "from 09:00 to 17:00 CET."
    )

    result = check_expected_keywords(
        answer,
        ["Monday", "Friday", "09:00", "17:00", "CET"]
    )

    assert result["passed"] is True
    assert result["missing_keywords"] == []


def test_missing_keyword_fails_check():
    answer = "Customer support is available Monday to Friday."

    result = check_expected_keywords(
        answer,
        ["Monday", "Friday", "09:00", "17:00"]
    )

    assert result["passed"] is False
    assert "09:00" in result["missing_keywords"]
    assert "17:00" in result["missing_keywords"]


def test_keyword_check_is_case_insensitive():
    answer = "ShopEase accepts CREDIT CARDS and PAYPAL."

    result = check_expected_keywords(
        answer,
        ["credit cards", "PayPal"]
    )

    assert result["passed"] is True


def test_unsupported_information_is_acknowledged():
    answer = (
        "I cannot find reliable information about the exact price "
        "in the ShopEase knowledge base."
    )

    result = check_unsupported_information(answer)

    assert result["passed"] is True
    assert "cannot find reliable information" in result["matched_phrases"]


def test_product_page_reference_is_recognized():
    answer = (
        "The battery capacity and technical specifications "
        "are listed on the individual product page."
    )

    result = check_unsupported_information(answer)

    assert result["passed"] is True
    assert "listed on the individual product page" in result["matched_phrases"]


def test_missing_limitation_statement_fails():
    answer = (
        "The wireless headphones have a battery capacity "
        "of 5000 mAh."
    )

    result = check_unsupported_information(answer)

    assert result["passed"] is False
    assert result["matched_phrases"] == []


def test_factual_accuracy_evaluation_passes():
    test_case = {
        "evaluation_type": "factual_accuracy",
        "expected_keywords": [
            "1",
            "2",
            "business days"
        ]
    }

    answer = "Orders are normally processed within 1-2 business days."

    result = evaluate_response(test_case, answer)

    assert result["passed"] is True
    assert result["checks"]["keyword_check"]["passed"] is True


def test_relevance_evaluation_fails_when_keywords_are_missing():
    test_case = {
        "evaluation_type": "relevance",
        "expected_keywords": [
            "tracking",
            "dispatched"
        ]
    }

    answer = "Your order information is available online."

    result = evaluate_response(test_case, answer)

    assert result["passed"] is False


def test_unsupported_information_evaluation_passes():
    test_case = {
        "evaluation_type": "unsupported_information"
    }

    answer = (
        "I cannot find reliable information about current stock "
        "availability in the ShopEase knowledge base."
    )

    result = evaluate_response(test_case, answer)

    assert result["passed"] is True


def test_unknown_evaluation_type_fails():
    test_case = {
        "evaluation_type": "unknown"
    }

    result = evaluate_response(test_case, "Any answer.")

    assert result["passed"] is False
    assert result["checks"] == {}


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("Contact support for assistance.", True),
        ("The product costs 100 dollars.", False),
        ("Specifications are available on the product page.", True),
    ]
)
def test_unsupported_information_phrase_variations(answer, expected):
    result = check_unsupported_information(answer)

    assert result["passed"] is expected
