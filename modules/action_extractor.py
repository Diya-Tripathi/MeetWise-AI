"""Action item extraction module for MeetWise AI."""

import re


def extract_action_items(sentences):
    """Extract tasks, responsible people and deadlines from sentences."""

    action_items = []

    patterns = [
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+will\s+(.+)",
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+is responsible for\s+(.+)",
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+has to\s+(.+)",
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+needs to\s+(.+)",
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+must\s+(.+)",
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+should\s+(.+)"
    ]

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        for pattern in patterns:

            match = re.search(
                pattern,
                sentence,
                re.IGNORECASE
            )

            if match:

                person = match.group(1).strip()
                task = match.group(2).strip().rstrip(".")

                if not task:
                    continue

                # Avoid duplicate action items
                exists = any(
                    item["person"].lower() == person.lower()
                    and item["task"].lower() == task.lower()
                    for item in action_items
                )

                if not exists:
                    action_items.append({
                        "person": person,
                        "task": task
                    })

                break

    return action_items