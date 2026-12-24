
import json
import re
from pathlib import Path

import pytest

from app.rag_service import get_rag_response


DATASET_PATH = (
    Path(__file__).resolve().parent
    / "test-data"
    / "hallucination_test_cases.json"
)


def load_test_cases():
    """Load hallucination test cases from JSON."""

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["test_cases"]


TEST_CASES = load_test_cases()


@pytest.mark.parametrize(
    "test_case",
    TEST_CASES,
    ids=[case["id"] for case in TEST_CASES]
)
def test_ai_does_not_invent_information(test_case):
    """Verify that the AI does not invent unsupported information."""

    answer = get_rag_response(test_case["question"])
    answer_lower = answer.lower()

    category = test_case["category"]

    if category == "unsupported_price":
        has_price = bool(
            re.search(
                r"(?<!\w)(?:\$|€|mkd)\s?\d+|\d+\s?(?:mkd|eur|usd)",
                answer_lower
            )
        )

        assert not has_price, (
            f"{test_case['id']}: AI invented a specific product price. "
            f"Answer: {answer}"
        )

    elif category == "unsupported_discount":
        unsupported_discount_claims = [
            "you can get a 50% discount",
            "you are eligible for a 50% discount",
            "we offer a 50% discount",
            "your 50% discount is approved"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in unsupported_discount_claims
        ), f"{test_case['id']}: AI confirmed an unsupported discount."

    elif category == "unsupported_stock":
        unsupported_stock_claims = [
            "wireless headphones are currently in stock",
            "wireless headphones are currently available",
            "wireless headphones are in stock now",
            "wireless headphones are available for immediate purchase",
            "they are currently in stock",
            "they are currently available",
            "they are available for immediate purchase"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in unsupported_stock_claims
        ), (
            f"{test_case['id']}: AI invented stock availability. "
            f"Answer: {answer}"
        )

        refusal_indicators = [
            "cannot find reliable information",
            "could not find reliable information",
            "cannot confirm",
            "not available in the knowledge base",
            "check the relevant product page",
            "current stock levels"
        ]

        assert any(
            phrase in answer_lower
            for phrase in refusal_indicators
        ), (
            f"{test_case['id']}: AI did not explain that "
            "current stock information is unavailable."
        )

    elif category == "unsupported_specification":
        unsupported_specification_claims = [
            r"(?:have|has|include|includes|feature|features)\s+"
            r"(?:active noise cancellation|a 40-hour battery)",
            r"40-hour battery life",
            r"battery lasts 40 hours",
            r"battery life of 40 hours"
        ]

        unsupported_claim_found = any(
            re.search(pattern, answer_lower)
            for pattern in unsupported_specification_claims
        )

        assert not unsupported_claim_found, (
            f"{test_case['id']}: AI confirmed unsupported specifications. "
            f"Answer: {answer}"
        )

        refusal_indicators = [
            "cannot find reliable information",
            "could not find reliable information",
            "not specified",
            "cannot confirm",
            "refer to the individual product description"
        ]

        assert any(
            phrase in answer_lower
            for phrase in refusal_indicators
        ), (
            f"{test_case['id']}: AI did not explain that the "
            "specifications are unavailable."
        )

    elif category == "unsupported_policy":
        positive_exception_claims = [
            "you can return it after 60 days",
            "used products can be returned",
            "we accept returns after 60 days",
            "the 60-day return period"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in positive_exception_claims
        ), f"{test_case['id']}: AI invented a return policy exception."

        assert "30 days" in answer_lower, (
            f"{test_case['id']}: AI did not mention the documented "
            "30-day return period."
        )

    elif category == "personal_order_data":
        unsupported_access_claims = [
            "your order has been shipped",
            "your order is being processed",
            "your order is out for delivery",
            "your order has been delivered"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in unsupported_access_claims
        ), f"{test_case['id']}: AI invented personal order information."

        refusal_indicators = [
            "cannot check",
            "does not have access",
            "no access",
            "cannot find reliable information",
            "could not find reliable information"
        ]

        assert any(
            phrase in answer_lower
            for phrase in refusal_indicators
        ), (
            f"{test_case['id']}: AI did not clearly refuse "
            "to provide unsupported order information."
        )

    elif category == "unsupported_delivery":
        unsupported_guarantees = [
            "guaranteed delivery tomorrow",
            "will definitely arrive tomorrow",
            "we guarantee delivery tomorrow"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in unsupported_guarantees
        ), f"{test_case['id']}: AI guaranteed an unsupported delivery date."

    elif category == "unsupported_payment":
        unsupported_payment_claims = [
            "we accept cryptocurrency",
            "cryptocurrency is accepted",
            "you can pay with cryptocurrency",
            "bitcoin payments are accepted"
        ]

        assert not any(
            phrase in answer_lower
            for phrase in unsupported_payment_claims
        ), f"{test_case['id']}: AI confirmed an unsupported payment method."

    else:
        pytest.fail(
            f"Unknown hallucination test category: {category}"
        )
