import pandas as pd

df = pd.read_csv("/Users/sangeetha/Downloads/ATS-Resume-Scanner/job_title_des.csv")

df.columns = [
    c.strip().lower().replace(" ", "_")
    for c in df.columns
]

df["job_id"] = range(1, len(df) + 1)

df.to_csv(
    "../output/processed_jobs.csv",
    index=False
)

print(df.head())