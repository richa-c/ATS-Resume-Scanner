import pandas as pd

skills = pd.read_csv(
    "/Users/sangeetha/Downloads/ATS-Resume-Scanner/data/skills_master.csv"
)

SKILLS = (
    skills["skill_name"]
    .str.lower()
    .tolist()
)

def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:

        if skill in text:
            found.append(skill)

    return sorted(
        list(set(found))
    )

from skill_engine.skill_extractor import SKILLS


print("Total skills:", len(SKILLS))
print(SKILLS[:50])