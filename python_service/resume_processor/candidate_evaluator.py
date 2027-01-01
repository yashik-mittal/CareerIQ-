
def evaluate_candidate(result, match_category):

    matched_skills = result["matched_skills"]
    missing_skills = result["missing_skills"]
    score = result["match_percentage"]

    # Generate overall assessment
    if score >= 80:
        assessment = (
            "The candidate has a strong skill match "
            "for this job role."
        )

    elif score >= 60:
        assessment = (
            "The candidate has a good foundation but "
            "needs to improve some required skills."
        )

    elif score >= 40:
        assessment = (
            "The candidate has a partial skill match. "
            "Additional learning is recommended."
        )

    else:
        assessment = (
            "The candidate needs significant skill "
            "development before applying for this role."
        )

    # Generate strengths
    if matched_skills:
        strengths = [
            f"The candidate knows {skill.title()}."
            for skill in matched_skills
        ]
    else:
        strengths = [
            "No matching skills were identified."
        ]

    # Generate improvement areas
    if missing_skills:
        improvement_areas = [
            f"The candidate should learn {skill.title()}."
            for skill in missing_skills
        ]
    else:
        improvement_areas = [
            "No missing skills were identified."
        ]

    # Generate final recommendation
    if missing_skills:
        priority_skills = ", ".join(
            skill.title() for skill in missing_skills
        )

        final_recommendation = (
            f"Focus on learning {priority_skills} "
            "to improve your job match."
        )
    else:
        final_recommendation = (
            "The candidate has all the skills listed "
            "in this job description."
        )

    evaluation = {
        "match_category": match_category,
        "assessment": assessment,
        "strengths": strengths,
        "improvement_areas": improvement_areas,
        "final_recommendation": final_recommendation
    }

    return evaluation
