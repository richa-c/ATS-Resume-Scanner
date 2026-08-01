import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json
import pandas as pd
import config

resume_df = pd.read_csv(
    config.RESUME_TEXT_DATASET_CSV
)

stats = {
    "total_resumes":
        len(resume_df),

    "total_categories":
        resume_df["category"].nunique(),

    "avg_resume_length":
        int(
            resume_df["resume_text"]
            .fillna("")
            .str.len()
            .mean()
        )
}

with open(
    config.DATASET_STATS_JSON,
    "w"
) as f:

    json.dump(stats, f, indent=4)

print(stats)