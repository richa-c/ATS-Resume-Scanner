import pandas as pd
import json

from skill_engine.skill_extractor import extract_skills


jobs = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/ml-service/output/processed_jobs.csv"
)

profiles = []

for _, row in jobs.iterrows():

    text = f"""
    {row['job_title']}
    {row['job_description']}
    """

    skills = extract_skills(text)

    

    profiles.append({

    "job_id": row["job_id"],

    "job_title": row["job_title"],

    

    "job_description": row["job_description"],

    "job_skills": json.dumps(skills)
    })

profile_df = pd.DataFrame(
    profiles
)

profile_df.to_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/ml-service/output/job_profiles.csv",
    index=False
)

print(profile_df.head())