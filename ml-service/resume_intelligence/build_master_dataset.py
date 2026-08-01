import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

# PDF dataset from Sprint 1
pdf_df = pd.read_csv(
    config.RESUME_TEXT_DATASET_CSV
)

pdf_df = pdf_df.rename(
    columns={
        "resume_text": "text",
        "category": "category"
    }
)

pdf_df = pdf_df[
    ["text", "category"]
]

# Resume.csv dataset
resume_df = pd.read_csv(
    config.RESUME_CSV
)

resume_df = resume_df.rename(
    columns={
        "Resume_str": "text",
        "Category": "category"
    }
)

resume_df = resume_df[
    ["text", "category"]
]

# Combine
master_df = pd.concat(
    [pdf_df, resume_df],
    ignore_index=True
)

# Remove blanks
master_df = master_df.dropna()

# Remove duplicates
master_df = master_df.drop_duplicates()

master_df.to_csv(
    config.MASTER_RESUME_DATASET_CSV,
    index=False
)

print(master_df.shape)

print(
    master_df["category"]
    .value_counts()
)