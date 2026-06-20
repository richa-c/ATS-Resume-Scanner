def compare_skills(
    resume_skills,
    job_skills
):

    resume_set = set(
        resume_skills
    )

    job_set = set(
        job_skills
    )

    matched = (
        resume_set
        &
        job_set
    )

    missing = (
        job_set
        -
        resume_set
    )

    score = 0

    if len(job_set):

        score = (
            len(matched)
            /
            len(job_set)
        ) * 100

    return {

        "matched": sorted(
            list(matched)
        ),

        "missing": sorted(
            list(missing)
        ),

        "skill_match": round(
            score,
            2
        )
    }