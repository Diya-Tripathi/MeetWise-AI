
"""Evaluate the MeetWise AI machine learning classifier."""

import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

def evaluate_model():
    """Train and evaluate the classifier on separate data."""

    folder = os.path.dirname(__file__)

    dataset_path = os.path.join(
        folder, "meeting_dataset.csv"
    )

    df = pd.read_csv(dataset_path)

    X = df["sentence"]
    y = df["category"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.4,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2)
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            )
        )
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nMEETWISE AI MODEL EVALUATION")
    print("-" * 40)

    accuracy = accuracy_score(y_test, predictions)

    print("\nAccuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")

    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    print("\nConfusion Matrix:")

    print(confusion_matrix(
        y_test,
        predictions
    ))

if __name__ == "__main__":
    evaluate_model()