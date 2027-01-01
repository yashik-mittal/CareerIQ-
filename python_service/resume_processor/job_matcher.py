
def match_resume_with_job(resume_skills, job_description_skills):

    resume_skills = {skill.lower() for skill in resume_skills}
    job_skills = {skill.lower() for skill in job_description_skills}

    matched_skills = resume_skills.intersection(job_skills)
    missing_skills = job_skills.difference(resume_skills)

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "match_percentage": round(match_percentage, 2)
    }


def interpret_match_score(score):

    if score >= 80:
        return "Strong Match"

    elif score >= 60:
        return "Moderate Match"

    elif score >= 40:
        return "Low Match"

    else:
        return "Very Low Match"


# Testing code
if __name__ == "__main__":

    resume_skills = ["Python", "SQL", "Pandas"]

    job_description_skills = ["Python", "SQL", "Excel"]

    result = match_resume_with_job(
        resume_skills,
        job_description_skills
    )

    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
    print("Match Percentage:", result["match_percentage"], "%")
