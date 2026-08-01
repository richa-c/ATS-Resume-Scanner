import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import joblib
import config

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

from sklearn.metrics import accuracy_score

from xgboost import XGBClassifier

df = pd.read_csv(
    config.MASTER_RESUME_DATASET_CSV
)

df = df.dropna()

X = df["text"]
y = df["category"]

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=10000
)

X_vectorized = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

model = XGBClassifier(
    n_estimators=200,
    max_depth=8,
    learning_rate=0.1,
    objective="multi:softmax",
    eval_metric="mlogloss"
)

model.fit(X_train, y_train)

preds = model.predict(X_test)

acc = accuracy_score(
    y_test,
    preds
)

print(
    f"Accuracy: {acc:.4f}"
)

joblib.dump(
    model,
    config.RESUME_CLASSIFIER_MODEL
)

joblib.dump(
    vectorizer,
    config.TFIDF_VECTORIZER_MODEL
)

joblib.dump(
    label_encoder,
    config.LABEL_ENCODER_MODEL
)

print("Saved Models")