from ats_engine.ats_score_calculator import (
    calculate_ats_score
)

from ats_engine.ats_thresholds import (
    evaluate_score
)

def predict_ats_score(
    semantic_similarity,
    skill_match,
    missing_skills
):

    ats_score = calculate_ats_score(
        semantic_similarity,
        skill_match,
        missing_skills
    )

    evaluation = evaluate_score(
        ats_score
    )

    return {

        "ats_score":
            ats_score,

        "grade":
            evaluation["grade"],

        "recommendation":
            evaluation["recommendation"]
    }