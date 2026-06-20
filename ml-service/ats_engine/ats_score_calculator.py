def calculate_ats_score(
    semantic_similarity,
    skill_match,
    missing_skills
):
    penalty = len(missing_skills) * 2
    score = (

        semantic_similarity * 0.6

        +

        skill_match * 0.25
        +
        15
    )
    score -= penalty
    return round(score, 2)

print(
    calculate_ats_score(
        88,
        80,
        []
    )
)