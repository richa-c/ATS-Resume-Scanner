import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

df = pd.read_csv(config.JOB_TITLE_DES_CSV)

df.columns = [
    c.strip().lower().replace(" ", "_")
    for c in df.columns
]

df["job_id"] = range(1, len(df) + 1)

df.to_csv(
    config.PROCESSED_JOBS_CSV,
    index=False
)

print(df.head())