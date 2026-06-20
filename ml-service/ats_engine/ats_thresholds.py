def evaluate_score(
    ats_score
):

    if ats_score >= 90:

        return {
            "grade": "Excellent Match",
            "recommendation":
                "Strongly Recommend"
        }

    elif ats_score >= 75:

        return {
            "grade": "Good Match",
            "recommendation":
                "Shortlist"
        }

    elif ats_score >= 60:

        return {
            "grade": "Moderate Match",
            "recommendation":
                "Review Further"
        }

    else:

        return {
            "grade": "Low Match",
            "recommendation":
                "Not Recommended"
        }