from ats_engine.ats_predictor import (
    predict_ats_score
)

def generate_report(
    semantic_similarity,
    skill_match,
    matched_skills,
    missing_skills
):

    result = predict_ats_score(
        semantic_similarity,
        skill_match,
        missing_skills
    )

    report = {

        "ats_score":
            result["ats_score"],

        "grade":
            result["grade"],

        "recommendation":
            result["recommendation"],

        "semantic_similarity":
            semantic_similarity,

        "skill_match":
            skill_match,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills
    }

    return report


