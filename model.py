
import re
from pathlib import Path
import joblib
import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report


class SpamDetector:
    def __init__(
        self,
        dataset_path="Merged_Email_Spam_Dataset.csv",
        model_path="model/spam_detector.pkl"
        ):
        self.dataset_path = Path(dataset_path)
        self.model_path = Path(model_path)

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=10000,
            ngram_range=(1, 2)
        )

        self.model = MultinomialNB()
        self.is_trained = False
        self.accuracy = None
        self.report = None

        # Load existing model or train a new one
        if self.model_path.exists():
            print("\nExisting model found. Loading...")
            self.load_model(self.model_path)
        else:
            print("\nNo saved model found. Training new model...")
            self.train_model()
            self.save_model(self.model_path)


    # -------------------------------
    # Text preprocessing
    # -------------------------------
    @staticmethod
    def clean_text(text):
        text = str(text).lower()
        text = re.sub(r"\d+", "", text)
        text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # -------------------------------
    # Load dataset
    # -------------------------------
    def load_data(self):
        if not self.dataset_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.dataset_path}"
            )

        data = pd.read_csv(self.dataset_path)

        required_columns = {"Message", "Category"}

        if not required_columns.issubset(data.columns):
            raise ValueError(
                "Dataset must contain 'Message' and 'Category' columns."
            )

        data = data[["Message", "Category"]].dropna()

        data["Message"] = data["Message"].apply(self.clean_text)
        data["Category"] = (
            data["Category"].astype(str).str.strip().str.lower()
        )

        data = data[data["Category"].isin(["spam", "ham"])]
        data = data[data["Message"] != ""]

        if data["Category"].nunique() != 2:
            raise ValueError(
                "Dataset must contain both spam and ham messages."
            )

        return data

    # -------------------------------
    # Train model
    # -------------------------------
    def train_model(self):
        data = self.load_data()

        X = data["Message"]
        y = data["Category"].map({
            "ham": 0,
            "spam": 1
        })

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )

        X_train_vectorized = self.vectorizer.fit_transform(X_train)
        X_test_vectorized = self.vectorizer.transform(X_test)

        self.model.fit(X_train_vectorized, y_train)

        predictions = self.model.predict(X_test_vectorized)

        self.accuracy = accuracy_score(y_test, predictions)

        self.report = classification_report(
            y_test,
            predictions,
            target_names=["Ham", "Spam"],
            output_dict=True,
            zero_division=0
        )

        self.is_trained = True

    
    def save_model(self, filename=None):
        filename = Path(filename) if filename else self.model_path
        filename.parent.mkdir(parents=True, exist_ok=True)

        joblib.dump({
            "vectorizer": self.vectorizer,
            "model": self.model,
            "accuracy": self.accuracy,
            "report": self.report
        }, filename)

        print("\nModel saved successfully!")


    def load_model(self, filename=None):
        filename = Path(filename) if filename else self.model_path

        if not filename.exists():
            return False

        data = joblib.load(filename)

        self.vectorizer = data["vectorizer"]
        self.model = data["model"]
        self.accuracy = data["accuracy"]
        self.report = data.get("report")

        self.is_trained = True

        print("\nSaved model loaded successfully!")
        return True


    # -------------------------------
    # Predict message
    # -------------------------------
    def predict_spam(self, message):
        if not self.is_trained:
            raise RuntimeError("Model has not been trained.")

        cleaned_message = self.clean_text(message)

        if not cleaned_message:
            raise ValueError("Please enter a valid message.")

        vectorized_message = self.vectorizer.transform(
            [cleaned_message]
        )

        prediction = self.model.predict(vectorized_message)[0]

        probabilities = self.model.predict_proba(
            vectorized_message
        )[0]

        confidence = max(probabilities) * 100

        label = "Spam" if prediction == 1 else "Ham"

        return label, confidence

    # -------------------------------
    # Save user feedback
    # -------------------------------
    def save_feedback(self, message, correct_label):
        correct_label = correct_label.strip().lower()

        if correct_label not in ["spam", "ham"]:
            raise ValueError("Label must be either 'spam' or 'ham'.")

        new_data = pd.DataFrame([{
            "Category": correct_label,
            "Message": message
        }])

        if self.dataset_path.exists():
            new_data.to_csv(
                self.dataset_path,
                mode="a",
                header=False,
                index=False
            )
        else:
            new_data.to_csv(
                self.dataset_path,
                index=False
            )
