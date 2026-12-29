"""Decision extraction module for MeetWise AI."""

import re


def extract_decisions(sentences):
    """Extract confirmed decisions from meeting sentences."""

    decision_patterns = [
        r"\bdecided to\b",
        r"\bit was decided that\b",
        r"\bthe team decided\b",
        r"\bagreed that\b",
        r"\bit was agreed that\b",
        r"\bapproved\b",
        r"\bfinali[sz]ed\b",
        r"\bconfirmed that\b",
        r"\bwill proceed with\b",
        r"\bselected\b",
        r"\bchosen\b",
        r"\bconsensus was\b",
        r"\bthe final decision\b",
        r"\bhas been accepted\b",
        r"\baccepted the proposal\b"
    ]

    suggestion_patterns = [
        r"\bproposed\b",
        r"\bsuggested\b",
        r"\bconsidering\b",
        r"\bmight\b",
        r"\bperhaps\b",
        r"\bshould consider\b",
        r"\bdiscussed the possibility\b"
    ]

    decisions = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        is_decision = any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in decision_patterns
        )

        is_suggestion = any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in suggestion_patterns
        )

        if is_decision and not is_suggestion:

            if sentence not in decisions:
                decisions.append(sentence)

    return decisions