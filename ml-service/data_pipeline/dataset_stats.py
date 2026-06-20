import json
import pandas as pd

resume_df = pd.read_csv(
    "../output/resume_text_dataset.csv"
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
    "../output/dataset_stats.json",
    "w"
) as f:

    json.dump(stats, f, indent=4)

print(stats)