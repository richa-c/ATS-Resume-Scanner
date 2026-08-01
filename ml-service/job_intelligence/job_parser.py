import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

df = pd.read_csv(
    config.JOB_TITLE_DES_CSV
)

df = df.rename(
    columns={
        "Job Title": "job_title",
        "Job Description": "job_description"
    }
)

df["job_id"] = range(
    1,
    len(df) + 1
)

df = df[
    [
        "job_id",
        "job_title",
        "job_description"
    ]
]

df.to_csv(
    config.PROCESSED_JOBS_CSV,
    index=False
)

print(df.head())
print(f"Total Jobs: {len(df)}")