
import re
from collections import Counter

from app.document_loader import load_and_chunk_documents


STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "i", "you",
    "we", "they", "he", "she", "it", "my", "your",
    "our", "their", "can", "do", "does", "did",
    "how", "what", "when", "where", "why", "who",
    "to", "of", "for", "in", "on", "at", "and",
    "or", "but", "get", "have", "has", "had"
}

SYNONYMS = {
    "money": ["refund"],
    "back": ["refund"],
    "return": ["refund"],
    "returns": ["refund"],
    "refunded": ["refund"],
    "refunds": ["refund"],
    "shipping": ["delivery"],
    "shipped": ["delivery"],
    "send": ["delivery"],
    "cost": ["price"],
    "costs": ["price"],
}


def normalize_word(word):
    """Normalize simple plural word forms."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"

    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]

    return word


def tokenize(text):
    """Convert text into normalized lowercase words."""
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())

    return [
        normalize_word(word)
        for word in words
        if word not in STOP_WORDS
    ]


def expand_query(query):
    """Expand query words with basic synonyms."""
    expanded_words = []

    for word in tokenize(query):
        expanded_words.append(word)

        if word in SYNONYMS:
            expanded_words.extend(SYNONYMS[word])

    return expanded_words


def calculate_score(query, document):
    """Calculate relevance using normalized words and synonyms."""
    query_words = expand_query(query)
    document_words = tokenize(document)

    if not query_words or not document_words:
        return 0

    document_frequency = Counter(document_words)
    score = 0

    for word in set(query_words):
        score += document_frequency[word]

    return score


def retrieve_relevant_chunks(query, top_k=3):
    """Retrieve the most relevant knowledge base chunks."""

    if not query or not query.strip():
        return []

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    chunks = load_and_chunk_documents()
    results = []

    for chunk in chunks:
        score = calculate_score(query, chunk["text"])

        if score > 0:
            results.append({
                **chunk,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
