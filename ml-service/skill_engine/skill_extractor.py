import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import config

skills = pd.read_csv(
    config.SKILLS_MASTER_CSV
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

if __name__ == "__main__":
    print("Total skills:", len(SKILLS))
    print(SKILLS[:50])