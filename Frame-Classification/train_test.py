# Train the frame classifier and check how well it works with cross-validation.
# Command:
#   python3 train_test.py labeled.csv

import sys

import joblib
import numpy
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import GroupShuffleSplit, StratifiedGroupKFold

if len(sys.argv) != 2:
    sys.exit("Usage: python3 train_test.py labeled.csv")
INPUT_FILE = sys.argv[1]


def make_vectorizer():
    return TfidfVectorizer(min_df=3, max_df=0.5, ngram_range=(1, 1), sublinear_tf=True)


def make_model():
    return LogisticRegression(solver="lbfgs", random_state=42, max_iter=1000,
                              C=0.1, class_weight="balanced")

# hand labeled paragraphs
data = pd.read_csv(INPUT_FILE, encoding="utf-8")
data = data.rename(columns={"v1": "label", "v2": "text", "v3": "ID"})
data = data.dropna(subset=["label", "text", "ID"]).copy()   # drop blank rows at the bottom
data["label"] = data["label"].astype(int)

# article number from the paragraph ID
data["article_id"] = data["ID"].str.extract(r"^(A\d+)")


folds = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)

fold_acc = []
fold_f1 = []
all_actual = []
all_predicted = []

for fold, (train_rows, test_rows) in enumerate(
        folds.split(data["text"], data["label"], groups=data["article_id"]), start=1):
    fold_train = data.iloc[train_rows]
    fold_test = data.iloc[test_rows]

    vectorizer = make_vectorizer()
    X_train = vectorizer.fit_transform(fold_train["text"])
    X_test = vectorizer.transform(fold_test["text"])

    model = make_model()
    model.fit(X_train, fold_train["label"])
    predicted = model.predict(X_test)

    acc = accuracy_score(fold_test["label"], predicted)
    f1 = f1_score(fold_test["label"], predicted, average="macro", zero_division=0)
    fold_acc.append(acc)
    fold_f1.append(f1)
    all_actual.extend(fold_test["label"])
    all_predicted.extend(predicted)

    print(f"Fold {fold}: accuracy={acc:.3f}, macro F1={f1:.3f} "
          f"({fold_test['article_id'].nunique()} test articles, {len(fold_test)} paragraphs)")

print(f"\nCross-validation accuracy: mean={numpy.mean(fold_acc):.3f}, std={numpy.std(fold_acc):.3f}")
print(f"Cross-validation macro F1: mean={numpy.mean(fold_f1):.3f}, std={numpy.std(fold_f1):.3f}")

print("\nCross-validation Classification Report (all folds combined):")
print(classification_report(all_actual, all_predicted, labels=[1, 2, 3], zero_division=0))

print("\nCross-validation Confusion Matrix (all folds combined):")
print(confusion_matrix(all_actual, all_predicted, labels=[1, 2, 3]))

# train on 70%, the rest are held out
splitter = GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=42)
train_rows, test_rows = next(splitter.split(data, data["label"], groups=data["article_id"]))
train_data = data.iloc[train_rows]
test_data = data.iloc[test_rows]

vectorizer = make_vectorizer()
X_train = vectorizer.fit_transform(train_data["text"])
model = make_model()
model.fit(X_train, train_data["label"])

joblib.dump(model, "trained_model.pkl")
joblib.dump(vectorizer, "trained_vectorizer.pkl")


names = {1: "background", 2: "reciprocity", 3: "econ"}   

all_results = data[["ID", "text"]].copy()
all_results["actual"] = data["label"]
all_results["predicted"] = model.predict(vectorizer.transform(data["text"]))
all_results["split"] = "train"
all_results.loc[test_data.index, "split"] = "test"
all_results["correct"] = all_results["actual"] == all_results["predicted"]
all_results.to_csv("predictions_all.csv", index=False, encoding="utf-8-sig")

test_results = all_results[all_results["split"] == "test"].drop(columns="split")
test_results["actual_label"] = test_results["actual"].map(names)
test_results["predicted_label"] = test_results["predicted"].map(names)
test_results.to_csv("predictions.csv", index=False, encoding="utf-8-sig")

print("\nSaved: trained_model.pkl, trained_vectorizer.pkl, predictions.csv, predictions_all.csv")
