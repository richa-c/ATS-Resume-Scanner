import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import joblib
import config

from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

df = pd.read_csv(
    config.RESUME_TEXT_DATASET_CSV
)

df = df.dropna(subset=["resume_text"])

X = df["resume_text"]
y = df["category"]

vectorizer = joblib.load(
    config.TFIDF_VECTORIZER_MODEL
)

encoder = joblib.load(
    config.LABEL_ENCODER_MODEL
)

model = joblib.load(
    config.RESUME_CLASSIFIER_MODEL
)

X = vectorizer.transform(X)

y_encoded = encoder.transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42
)

predictions = model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions
    )
)