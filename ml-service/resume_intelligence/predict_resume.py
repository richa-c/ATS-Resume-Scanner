import joblib

model = joblib.load(
    "../../models/resume_classifier.pkl"
)

vectorizer = joblib.load(
    "../../models/tfidf_vectorizer.pkl"
)

encoder = joblib.load(
    "../../models/label_encoder.pkl"
)

sample_text = """
Experienced Java developer
with Spring Boot, AWS and Docker.
"""

vector = vectorizer.transform(
    [sample_text]
)

prediction = model.predict(
    vector
)

category = encoder.inverse_transform(
    prediction
)

print(
    f"Predicted Category: {category[0]}"
)