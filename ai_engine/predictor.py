"""Prediction engine for MeetWise AI sentence classification."""

import os
import joblib
import streamlit as st


@st.cache_resource
def load_model():
    """Load the previously trained meeting classifier."""

    folder = os.path.dirname(__file__)

    model_path = os.path.join(
        folder, "meeting_classifier.pkl"
    )

    if not os.path.exists(model_path):
        raise FileNotFoundError(
            "Trained model not found. "
            "Run train_classifier.py first."
        )

    return joblib.load(model_path)


def predict_category(input_sentence):
    """Predict the category of a meeting sentence."""

    model = load_model()

    prediction = model.predict([input_sentence])

    probabilities = model.predict_proba([input_sentence])[0]

    confidence = max(probabilities) * 100

    return {
        "sentence": input_sentence,
        "category": prediction[0],
        "confidence": round(confidence, 2)
    }


if __name__ == "__main__":

    test_sentences = [
        "Ankit will prepare the presentation.",
        "The team approved the new design.",
        "The project may miss its deadline.",
        "Client approval is still pending.",
        "The team discussed weekly progress."
    ]

    print("\nMEETWISE AI - SENTENCE CLASSIFICATION")
    print("-" * 45)

    for test_sentence in test_sentences:

        result = predict_category(test_sentence)

        print("\nSentence:", result["sentence"])
        print("Predicted Category:", result["category"])
        print("Confidence:", result["confidence"], "%")