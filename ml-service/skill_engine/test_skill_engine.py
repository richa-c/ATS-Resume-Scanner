import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from skill_engine.skill_extractor import extract_skills
from skill_engine.skill_matcher import compare_skills

resume_text = """
Java Developer with AWS,
Spring Boot and SQL.
"""

job_text = """
Looking for Java Developer
with AWS, Docker,
Spring Boot and SQL.
"""

resume_skills = extract_skills(
    resume_text
)

job_skills = extract_skills(
    job_text
)

result = compare_skills(
    resume_skills,
    job_skills
)

print(result)