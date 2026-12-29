"""Meeting summarization module for MeetWise AI."""

import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


def generate_summary(sentences, summary_length=3):
    """
    Generate an extractive meeting summary using TF-IDF scoring.
    Prioritises meaningful discussion, decisions and important updates.
    """

    if not sentences:
        return "No meeting content available."

    # Remove empty sentences and standalone meeting titles
    cleaned_sentences = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        if re.fullmatch(
            r"(meeting|project|team|weekly|monthly)?\s*(meeting|review|discussion)?\s*",
            sentence,
            re.IGNORECASE
        ):
            continue

        cleaned_sentences.append(sentence)

    if not cleaned_sentences:
        return "No meaningful meeting discussion available."

    if len(cleaned_sentences) <= summary_length:
        return " ".join(cleaned_sentences)

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    sentence_vectors = vectorizer.fit_transform(
        cleaned_sentences
    )

    sentence_scores = np.asarray(
        sentence_vectors.sum(axis=1)
    ).flatten()

    # Give slightly higher importance to decisions and project updates
    for index, sentence in enumerate(cleaned_sentences):

        if re.search(
            r"\b(decided|approved|confirmed|finalized|completed|progress|reviewed)\b",
            sentence,
            re.IGNORECASE
        ):
            sentence_scores[index] *= 1.2

    # Select the most important sentences
    important_indices = np.argsort(
        sentence_scores
    )[-summary_length:]

    important_indices = sorted(important_indices)

    summary = [
        cleaned_sentences[index]
        for index in important_indices
    ]

    return " ".join(summary)