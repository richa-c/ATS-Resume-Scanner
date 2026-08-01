import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

from matching_engine.semantic_matcher import (
    semantic_match
)

from matching_engine.match_analyzer import (
    analyze_match
)

job_df = pd.read_pickle(
    config.JOB_PROFILES_PICKLE
)

java_jobs = job_df[
    job_df["job_title"].str.contains(
        "java developer",
        case=False,
        na=False
    )
]

print(java_jobs[["job_title", "job_skills"]].head(20))

job = java_jobs.iloc[0]

resume_text = """
Java Developer with AWS,
Spring Boot and SQL.
"""

resume_skills = [
    "java",
    "aws",
    "spring boot",
    "sql"
]

job_skills = eval(
    job["job_skills"]
)

similarity = semantic_match(
    resume_text,
    job["embedding"]
)

result = analyze_match(
    similarity,
    resume_skills,
    job_skills,

)

print(result)

print(job["job_title"])
print(job["job_skills"])