from .resume_job_orchestrator import (
    analyze_resume_job
)

resume_text = """
Senior Java Developer
Spring Boot
AWS
SQL
"""

job_description = """
Looking for a Java Developer.

Required:
Java
Spring Boot
AWS
Docker
"""

result = analyze_resume_job(
    resume_text,
    job_description
)

print(result)