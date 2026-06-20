from skill_engine.skill_extractor import (
    extract_skills
)

from skill_engine.skill_matcher import (
    compare_skills
)

from matching_engine.semantic_similarity import (
    calculate_similarity
)

from ats_engine.ats_report_generator import (
    generate_report
)


def analyze_resume_job(
    resume_text,
    job_description
):

    # ----------------------------------
    # Resume Skills
    # ----------------------------------

    resume_skills = extract_skills(
        resume_text
    )

    # ----------------------------------
    # Job Skills
    # ----------------------------------

    job_skills = extract_skills(
        job_description
    )

    # ----------------------------------
    # Semantic Similarity
    # ----------------------------------

    semantic_similarity = (
        calculate_similarity(
            resume_text,
            job_description
        )
    )

    # ----------------------------------
    # Skill Matching
    # ----------------------------------

    skill_result = compare_skills(
        resume_skills,
        job_skills
    )

    # ----------------------------------
    # ATS Report
    # ----------------------------------

    report = generate_report(
        semantic_similarity=
            semantic_similarity,

        skill_match=
            skill_result[
                "skill_match"
            ],

        matched_skills=
            skill_result[
                "matched"
            ],

        missing_skills=
            skill_result[
                "missing"
            ]
    )

    return report