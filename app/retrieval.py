
import math
import re
from collections import Counter

from app.document_loader import load_and_chunk_documents


STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "i", "you",
    "we", "they", "he", "she", "it", "my", "your",
    "our", "their", "can", "do", "does", "did",
    "how", "what", "when", "where", "why", "who",
    "to", "of", "for", "in", "on", "at", "and",
    "or", "but", "get", "have", "has", "had",
    "does", "please", "could", "would"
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
    "sending": ["delivery"],
    "cost": ["price"],
    "costs": ["price"],
    "payment": ["pay"],
    "payments": ["pay"],
    "purchase": ["order"],
    "purchases": ["order"],
    "bought": ["order"],
    "buy": ["order"],
    "track": ["tracking"],
    "tracked": ["tracking"],
}


MINIMUM_SCORE = 0.15
PHRASE_MATCH_BONUS = 2.0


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


def calculate_idf(term, document_frequency, total_documents):
    """Calculate inverse document frequency."""

    frequency = document_frequency.get(term, 0)

    return math.log(
        (total_documents + 1) / (frequency + 1)
    ) + 1


def calculate_score(
    query,
    document,
    document_frequency=None,
    total_documents=1
):
    """Calculate relevance using TF-IDF and phrase matching."""

    query_words = expand_query(query)
    document_words = tokenize(document)

    if not query_words or not document_words:
        return 0.0

    document_counts = Counter(document_words)

    if document_frequency is None:
        document_frequency = Counter()

    score = 0.0

    for word in set(query_words):
        term_frequency = document_counts[word]

        if term_frequency > 0:
            idf = calculate_idf(
                word,
                document_frequency,
                total_documents
            )

            score += term_frequency * idf

    normalized_score = score / math.sqrt(len(document_words))

    normalized_query = " ".join(tokenize(query))
    normalized_document = " ".join(document_words)

    if (
        normalized_query
        and normalized_query in normalized_document
    ):
        normalized_score += PHRASE_MATCH_BONUS

    return normalized_score


def retrieve_relevant_chunks(query, top_k=3):
    """Retrieve the most relevant knowledge base chunks."""

    if not query or not query.strip():
        return []

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    chunks = load_and_chunk_documents()

    if not chunks:
        return []

    tokenized_documents = [
        tokenize(chunk["text"])
        for chunk in chunks
    ]

    document_frequency = Counter()

    for words in tokenized_documents:
        document_frequency.update(set(words))

    total_documents = len(chunks)

    results = []

    for chunk in chunks:
        score = calculate_score(
            query,
            chunk["text"],
            document_frequency,
            total_documents
        )

        if score >= MINIMUM_SCORE:
            results.append({
                **chunk,
                "score": round(score, 4)
            })

    results.sort(
        key=lambda item: (
            -item["score"],
            item["source"],
            item["chunk_index"]
        )
    )

    return results[:top_k]
