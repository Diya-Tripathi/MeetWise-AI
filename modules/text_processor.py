import re
import nltk
from nltk.tokenize import sent_tokenize

# Download sentence tokenizer data
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)


def clean_text(text):
    """Clean and standardise meeting transcript."""

    if not isinstance(text, str):
        raise TypeError("Transcript must be a string.")

    # Preserve line breaks while removing unnecessary spaces
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:
        line = re.sub(r"[ \t]+", " ", line)
        line = re.sub(r"\s+([.,!?;:])", r"\1", line)
        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def split_sentences(text):
    """Split transcript into individual sentences."""

    if not text.strip():
        return []

    sentences = []

    # Process each line separately
    for line in text.splitlines():

        line = line.strip()

        if line:
            sentences.extend(sent_tokenize(line))

    return sentences


def process_transcript(text):
    """Process the complete meeting transcript."""

    cleaned_text = clean_text(text)
    sentences = split_sentences(cleaned_text)

    return {
        "cleaned_text": cleaned_text,
        "sentences": sentences,
        "sentence_count": len(sentences)
    }