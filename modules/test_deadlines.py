from modules.deadline_detector import detect_deadlines

test_sentences = [
    "Diya will submit the report by Friday.",
    "Ankit will complete the frontend by next Wednesday.",
    "The team will review the project on Monday.",
    "The presentation must be ready tomorrow.",
    "The project deadline is 15 January 2027."
]

results = detect_deadlines(test_sentences)

print("\nMEETWISE AI - DEADLINE DETECTION TEST")
print("-" * 45)

for item in results:
    print("\nSentence:", item["sentence"])
    print("Detected Date:", item["date"])