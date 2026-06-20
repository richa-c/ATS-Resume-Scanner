import pandas as pd

df = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/job_title_des.csv"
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
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/ml-service/output/processed_jobs.csv",
    index=False
)

print(df.head())
print(f"Total Jobs: {len(df)}")