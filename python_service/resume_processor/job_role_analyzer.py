
# Required skills for different job roles

JOB_ROLES = {

    "Data Analyst": [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Excel",
        "Power BI",
        "Tableau",
        "Statistics",
        "Matplotlib"
    ],

    "Java Developer": [
        "Java",
        "SQL",
        "MySQL",
        "Git",
        "Spring Boot",
        "JavaScript"
    ],

    "Machine Learning Engineer": [
        "Python",
        "NumPy",
        "Pandas",
        "Machine Learning",
        "Deep Learning",
        "Scikit-learn",
        "TensorFlow"
    ]

}


# Function to analyze skill gaps

def analyze_skill_gap(candidate_skills, job_role):

    if job_role not in JOB_ROLES:
        raise ValueError("Job role not available")

    required_skills = JOB_ROLES[job_role]

    # Convert skills into lowercase sets
    candidate_set = {skill.lower() for skill in candidate_skills}

    required_set = {skill.lower() for skill in required_skills}

    # Find matched skills
    matched = candidate_set.intersection(required_set)

    # Find missing skills
    missing = required_set.difference(candidate_set)

    # Calculate skill coverage
    percentage = (len(matched) / len(required_set)) * 100

    return {
        "job_role": job_role,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "coverage_percentage": round(percentage, 2)
    }


# Independent testing

if __name__ == "__main__":

    candidate_skills = [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Matplotlib"
    ]

    result = analyze_skill_gap(
        candidate_skills,
        "Data Analyst"
    )

    print("\nJOB ROLE:", result["job_role"])

    print("\nMATCHED SKILLS:")
    for skill in result["matched_skills"]:
        print("-", skill)

    print("\nMISSING SKILLS:")
    for skill in result["missing_skills"]:
        print("-", skill)

    print("\nSKILL COVERAGE:",
          result["coverage_percentage"], "%")
