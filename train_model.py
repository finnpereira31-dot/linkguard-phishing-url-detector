"""Reproduce the seven-feature logistic regression experiment from the notebook."""
from pathlib import Path
import argparse
import json
import re
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report

FEATURES = ["url_length", "count_dots", "has_suspicious_words",
            "count_slashes", "has_at_symbol", "count_digits", "has_ip"]
KEYWORDS = ("login", "verify", "secure", "account", "update", "bank")
THRESHOLD = 0.30

def extract_features(url):
    return [len(url), url.count("."), int(any(w in url.lower() for w in KEYWORDS)),
            url.count("/"), int("@" in url), sum(c.isdigit() for c in url),
            int(bool(re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", url)))]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", help="Original CSV or single-file ZIP containing the CSV")
    args = parser.parse_args()
    df = pd.read_csv(args.dataset)
    labels = df["Label"].map({"good": 0, "bad": 1})
    if labels.isna().any() or df["URL"].isna().any():
        raise ValueError("Unexpected missing URL or label; inspect your dataset.")
    X = pd.DataFrame(df.URL.map(extract_features).tolist(), columns=FEATURES)
    X_train, X_test, y_train, y_test = train_test_split(
        X, labels, test_size=0.2, random_state=42, stratify=labels
    )
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= THRESHOLD).astype(int)
    report = classification_report(y_test, predictions, output_dict=True)
    output = {
        "features": FEATURES,
        "coefficients": model.coef_[0].tolist(),
        "intercept": float(model.intercept_[0]),
        "threshold": THRESHOLD,
        "metrics": {
            "dataset_size": len(df),
            "training_size": len(X_train),
            "test_size": len(X_test),
            "accuracy": report["accuracy"],
            "phishing_precision": report["1"]["precision"],
            "phishing_recall": report["1"]["recall"],
            "phishing_f1": report["1"]["f1-score"],
            "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
        },
    }
    target = Path(__file__).resolve().parent / "model.json"
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output["metrics"], indent=2))

if __name__ == "__main__":
    main()
