import pandas as pd
import joblib

from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

df = pd.read_csv(
    "../output/resume_text_dataset.csv"
)

df = df.dropna(subset=["resume_text"])

X = df["resume_text"]
y = df["category"]

vectorizer = joblib.load(
    "../models/tfidf_vectorizer.pkl"
)

encoder = joblib.load(
    "../models/label_encoder.pkl"
)

model = joblib.load(
    "../models/resume_classifier.pkl"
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