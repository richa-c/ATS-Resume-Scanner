import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import joblib
import config

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

jobs = pd.read_csv(
    config.JOB_PROFILES_CSV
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
    config.JOB_PROFILES_PICKLE
)

print(
    "Embeddings Generated"
)