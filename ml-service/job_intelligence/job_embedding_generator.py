import pandas as pd
import joblib

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

jobs = pd.read_csv(
    "../output/job_profiles.csv"
)

embeddings = []

for _, row in jobs.iterrows():

    text = f"""
    {row['job_title']}
    {row['job_description']}
    """

    vector = model.encode(
        text
    )

    embeddings.append(
        vector.tolist()
    )

jobs["embedding"] = embeddings

jobs.to_pickle(
    "../output/job_profiles_with_embeddings.pkl"
)

print(
    "Embeddings Generated"
)