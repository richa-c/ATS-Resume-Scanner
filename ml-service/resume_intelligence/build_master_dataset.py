import pandas as pd

# PDF dataset from Sprint 1
pdf_df = pd.read_csv(
    "../output/resume_text_dataset.csv"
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
    "../../archive/Resume/Resume.csv"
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
    "../output/master_resume_dataset.csv",
    index=False
)

print(master_df.shape)

print(
    master_df["category"]
    .value_counts()
)