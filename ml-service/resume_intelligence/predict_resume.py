import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import joblib
import config

model = joblib.load(
    config.RESUME_CLASSIFIER_MODEL
)

vectorizer = joblib.load(
    config.TFIDF_VECTORIZER_MODEL
)

encoder = joblib.load(
    config.LABEL_ENCODER_MODEL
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