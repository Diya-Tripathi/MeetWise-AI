import pandas as pd
import os
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def train_model():

    # Locate the dataset
    folder = os.path.dirname(__file__)

    dataset_path = os.path.join(
        folder, "meeting_dataset.csv"
    )

    model_path = os.path.join(
        folder, "meeting_classifier.pkl"
    )

    # Load the training data
    df = pd.read_csv(dataset_path)

    X = df["sentence"]
    y = df["category"]

    # Create the machine learning pipeline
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

    # Train the model
    model.fit(X, y)

    # Save the trained model
    joblib.dump(model, model_path)

    print("Model trained successfully!")
    print("Model saved at:", model_path)

    print("\nTraining examples:", len(df))
    print("Categories learned:", list(model.classes_))

if __name__ == "__main__":
    train_model()