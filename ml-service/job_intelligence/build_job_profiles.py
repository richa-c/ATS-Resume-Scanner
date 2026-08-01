import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import json
import config

from skill_engine.skill_extractor import extract_skills


jobs = pd.read_csv(
    config.PROCESSED_JOBS_CSV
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
    config.JOB_PROFILES_CSV,
    index=False
)

print(profile_df.head())