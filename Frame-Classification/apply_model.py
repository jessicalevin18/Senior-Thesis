# Use the trained model to label new paragraphs.
#Command:
#   python3 apply_model.py new_paragraphs.csv new_predictions.csv
#
# Needs trained_model.pkl and trained_vectorizer.pkl from train_test.py

import sys

import joblib
import pandas as pd

if len(sys.argv) != 3:
    sys.exit("Usage: python3 apply_model.py new_paragraphs.csv new_predictions.csv")
INPUT_FILE = sys.argv[1]
OUTPUT_FILE = sys.argv[2]

model = joblib.load("trained_model.pkl")
vectorizer = joblib.load("trained_vectorizer.pkl")

# load the paragraphs and drop rows without an ID or text
data = pd.read_csv(INPUT_FILE, encoding="utf-8")
data = data.rename(columns={"id": "ID"})
data = data.dropna(subset=["ID", "text"]).copy()
data["text"] = data["text"].astype(str)

# label each paragraph (1, 2 or 3)
data["predicted"] = model.predict(vectorizer.transform(data["text"]))

data.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

print("Paragraphs classified:", len(data))
print(data["predicted"].value_counts())
print("Saved:", OUTPUT_FILE)
