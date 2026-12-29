"""Deadline detection module for MeetWise AI."""

import re
from datetime import date, timedelta
from dateutil import parser


def detect_deadlines(sentences):
    """Identify dates and deadlines in meeting sentences."""

    deadlines = []

    today = date.today()

    # Specific calendar dates
    date_pattern = (
        r"\b\d{1,2}(?:st|nd|rd|th)?\s+"
        r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
        r"(?:\s+\d{4})?\b"
        r"|\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"
    )

    # Weekday names
    weekdays = {
        "monday": 0,
        "tuesday": 1,
        "wednesday": 2,
        "thursday": 3,
        "friday": 4,
        "saturday": 5,
        "sunday": 6
    }

    weekday_pattern = (
        r"\b(?:(next|this)\s+)?"
        r"(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b"
    )

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        # Detect specific dates
        matches = re.findall(
            date_pattern,
            sentence,
            re.IGNORECASE
        )

        for date_text in matches:

            try:
                parsed_date = parser.parse(
                    date_text,
                    fuzzy=True,
                    dayfirst=True
                ).date()

                deadlines.append({
                    "sentence": sentence,
                    "date": parsed_date.strftime("%d %B %Y")
                })

            except (ValueError, OverflowError):
                continue

        # Detect weekdays
        weekday_matches = re.finditer(
            weekday_pattern,
            sentence,
            re.IGNORECASE
        )

        for match in weekday_matches:

            prefix = match.group(1)
            weekday_name = match.group(2).lower()

            target_day = weekdays[weekday_name]

            days_ahead = (
                target_day - today.weekday()
            ) % 7

            if days_ahead == 0:
                days_ahead = 7

            if prefix and prefix.lower() == "next":
                if days_ahead < 7:
                    days_ahead += 7

            detected_date = today + timedelta(
                days=days_ahead
            )

            deadlines.append({
                "sentence": sentence,
                "date": detected_date.strftime("%d %B %Y")
            })

        # Detect today, tomorrow and day after tomorrow
        relative_dates = {
            "today": 0,
            "tomorrow": 1,
            "day after tomorrow": 2
        }

        for phrase, offset in relative_dates.items():

            if re.search(
                r"\b" + re.escape(phrase) + r"\b",
                sentence,
                re.IGNORECASE
            ):

                detected_date = today + timedelta(
                    days=offset
                )

                deadlines.append({
                    "sentence": sentence,
                    "date": detected_date.strftime("%d %B %Y")
                })

    return deadlines