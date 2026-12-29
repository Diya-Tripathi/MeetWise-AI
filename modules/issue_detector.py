"""Issue and risk detection module for MeetWise AI."""

import re


def detect_issues(sentences):
    """Detect unresolved issues and potential project risks."""

    issue_patterns = [
        r"\bpending\b",
        r"\bunresolved\b",
        r"\bnot yet\b",
        r"\bwaiting for\b",
        r"\bblocked\b",
        r"\bneeds clarification\b",
        r"\bunclear\b",
        r"\bnot decided\b",
        r"\bto be confirmed\b",
        r"\bfollow[- ]up required\b",
        r"\bstill need\b",
        r"\bunable to\b",
        r"\bawaiting\b"
    ]

    risk_patterns = [
        r"\bat risk\b",
        r"\bdelay(?:ed)?\b",
        r"\bbehind schedule\b",
        r"\bmay fail\b",
        r"\bproblem\b",
        r"\bconcern\b",
        r"\bmajor issue\b",
        r"\bshortage\b",
        r"\bdependency\b",
        r"\bdeadline may be missed\b"
    ]

    resolution_patterns = [
        r"\bagreed to\b",
        r"\bdecided to\b",
        r"\bcompleted\b",
        r"\bresolved\b",
        r"\bapproved\b"
    ]

    issues = []
    risks = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        is_resolved_or_agreed = any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in resolution_patterns
        )

        if not is_resolved_or_agreed:

            if any(
                re.search(pattern, sentence, re.IGNORECASE)
                for pattern in issue_patterns
            ):
                issues.append(sentence)

        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in risk_patterns
        ):
            risks.append(sentence)

    return {
        "issues": list(dict.fromkeys(issues)),
        "risks": list(dict.fromkeys(risks))
    }