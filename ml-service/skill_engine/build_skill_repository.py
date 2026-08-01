import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from collections import Counter
import config

skills = pd.read_csv(
    config.SKILLS_SEED_CSV
)["skill"].tolist()

skills = [s.lower() for s in skills]

resume_df = pd.read_csv(
    config.MASTER_RESUME_DATASET_CSV
)

job_df = pd.read_csv(
    config.JOB_TITLE_DES_CSV
)

counter = Counter()

# Resume scan
for text in resume_df["text"].fillna(""):

    text = text.lower()

    for skill in skills:

        if skill in text:
            counter[skill] += 1

# Job scan
for text in job_df["Job Description"].fillna(""):

    text = text.lower()

    for skill in skills:

        if skill in text:
            counter[skill] += 1

result = pd.DataFrame(
    counter.items(),
    columns=[
        "skill_name",
        "frequency"
    ]
)

result = result.sort_values(
    "frequency",
    ascending=False
)

result.to_csv(
    config.SKILLS_MASTER_CSV,
    index=False
)

print(result.head(20))