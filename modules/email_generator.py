
def generate_followup_email(
    meeting_title,
    summary,
    actions,
    decisions,
    deadlines,
    issues
):
    """Generate a structured follow-up email from meeting results."""

    email = []

    email.append("Subject: Meeting Follow-Up - " + meeting_title)
    email.append("")
    email.append("Hello Team,")
    email.append("")
    email.append("Thank you for attending the meeting.")
    email.append("")
    email.append("Here is a summary of the discussion:")
    email.append(summary or "No summary available.")
    email.append("")

    email.append("ACTION ITEMS:")

    if actions:
        for index, action in enumerate(actions, start=1):
            person = action.get("person", "Unassigned")
            task = action.get("task", "Task not specified")

            email.append(
                f"{index}. {task} - Responsible: {person}"
            )
    else:
        email.append("No action items identified.")

    email.append("")
    email.append("KEY DECISIONS:")

    if decisions:
        for decision in decisions:
            email.append("- " + str(decision))
    else:
        email.append("No decisions identified.")

    email.append("")
    email.append("IMPORTANT DATES:")

    if deadlines:
        for deadline in deadlines:
            date = deadline.get("date", "Date unavailable")
            sentence = deadline.get(
                "sentence", "No additional details"
            )
            email.append(f"- {date}: {sentence}")
    else:
        email.append("No deadlines identified.")

    email.append("")
    email.append("UNRESOLVED ISSUES:")

    if issues:
        for issue in issues:
            email.append("- " + str(issue))
    else:
        email.append("No unresolved issues identified.")

    email.append("")
    email.append("Please review your assigned tasks and keep "
                 "the team updated on your progress.")
    email.append("")
    email.append("Regards,")
    email.append("MeetWise AI")

    return "\n".join(email)
