from skill_engine.skill_matcher import compare_skills

def analyze_match(
    semantic_similarity,
    resume_skills,
    job_skills
):

    skill_result = compare_skills(
        resume_skills,
        job_skills
    )

    confidence = (
        semantic_similarity * 0.7
        +
        skill_result["skill_match"] * 0.3
    )

    return {

        "semantic_similarity":
            semantic_similarity,

        "skill_match":
            skill_result["skill_match"],

        "matched_skills":
            skill_result["matched"],

        "missing_skills":
            skill_result["missing"],

        "confidence_score":
            round(confidence, 2)
    }