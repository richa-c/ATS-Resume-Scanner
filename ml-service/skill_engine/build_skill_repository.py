import pandas as pd
from collections import Counter

skills = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/data/skills_seed.csv"
)["skill"].tolist()

skills = [s.lower() for s in skills]

resume_df = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/ml-service/output/master_resume_dataset.csv"
)

job_df = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/job_title_des.csv"
)

counter = Counter()

# Resume scan
for text in resume_df["text"].fillna(""):

    text = text.lower()

    for skill in skills:

        if skill in text:
            counter[skill] += 1

# Job scan
for text in job_df["Job Description"].fillna(""):

    text = text.lower()

    for skill in skills:

        if skill in text:
            counter[skill] += 1

result = pd.DataFrame(
    counter.items(),
    columns=[
        "skill_name",
        "frequency"
    ]
)

result = result.sort_values(
    "frequency",
    ascending=False
)

result.to_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/data/skills_master.csv",
    index=False
)

print(result.head(20))