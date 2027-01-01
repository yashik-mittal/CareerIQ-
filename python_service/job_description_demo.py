
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills

from resume_processor.job_matcher import (
    match_resume_with_job,
    interpret_match_score
)

from resume_processor.learning_recommender import recommend_learning
from resume_processor.profile_extractor import extract_candidate_profile
from resume_processor.pdf_report_generator import generate_pdf_report
from resume_processor.candidate_evaluator import evaluate_candidate

from resume_processor.job_config import (
    get_available_roles,
    get_job_description
)


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"
resume_text = extract_text_from_pdf(resume_path)

# STEP 2: Extract candidate profile
candidate_profile = extract_candidate_profile(resume_text)

# STEP 3: Extract resume skills
resume_skills = extract_skills(resume_text)


# STEP 4: Display available job roles
available_roles = get_available_roles()

print("\n========== AVAILABLE JOB ROLES ==========")

for index, role in enumerate(available_roles, start=1):
    print(index, ".", role)


# STEP 5: Ask user to select a role
try:
    choice = int(input("\nEnter job role number: "))

    if choice < 1 or choice > len(available_roles):
        print("Invalid choice! Please select a valid role.")
        exit()

except ValueError:
    print("Please enter a valid number.")
    exit()


# STEP 6: Get selected role
selected_role = available_roles[choice - 1]

print("\nSELECTED JOB ROLE:", selected_role)


# STEP 7: Get job description
job_description = get_job_description(selected_role)


# STEP 8: Extract job skills
job_skills = extract_skills(job_description)


# STEP 9: Match resume with job
result = match_resume_with_job(
    resume_skills,
    job_skills
)


# STEP 10: Interpret match score
match_category = interpret_match_score(
    result["match_percentage"]
)


# STEP 11: Generate recommendations
recommendations = recommend_learning(
    result["missing_skills"]
)


# STEP 12: Evaluate candidate
evaluation = evaluate_candidate(
    result,
    match_category
)


# STEP 13: Display candidate profile
print("\n========== CANDIDATE PROFILE ==========")

print("Name:", candidate_profile.get("name"))
print("Email:", candidate_profile.get("email"))
print("Phone:", candidate_profile.get("phone"))


# STEP 14: Display job match report
print("\n========== JOB MATCH REPORT ==========")

print("Selected Role:", selected_role)
print("Resume Skills:", resume_skills)
print("Required Skills:", job_skills)
print("Matched Skills:", result["matched_skills"])
print("Missing Skills:", result["missing_skills"])
print("Match Percentage:", result["match_percentage"], "%")
print("Match Category:", match_category)


# STEP 15: Display candidate evaluation
print("\n========== CANDIDATE EVALUATION ==========")

print("Assessment:", evaluation["assessment"])

print("\nStrengths:")
for strength in evaluation["strengths"]:
    print("-", strength)

print("\nAreas to Improve:")
for area in evaluation["improvement_areas"]:
    print("-", area)

print("\nFinal Recommendation:")
print(evaluation["final_recommendation"])


# STEP 16: Display learning recommendations
print("\n========== LEARNING RECOMMENDATIONS ==========")

for recommendation in recommendations:
    print(recommendation)


# STEP 17: Generate text report
report = f"""
CAREER INTELLIGENCE PLATFORM
JOB MATCH REPORT

SELECTED JOB ROLE:
{selected_role}

CANDIDATE PROFILE:
{candidate_profile}

RESUME SKILLS:
{resume_skills}

REQUIRED JOB SKILLS:
{job_skills}

MATCHED SKILLS:
{result["matched_skills"]}

MISSING SKILLS:
{result["missing_skills"]}

MATCH PERCENTAGE:
{result["match_percentage"]}%

MATCH CATEGORY:
{match_category}

CANDIDATE EVALUATION:
{evaluation}

LEARNING RECOMMENDATIONS:
{recommendations}
"""

with open("job_match_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\nText report generated successfully!")


# STEP 18: Generate PDF report
generate_pdf_report(
    candidate_profile,
    resume_skills,
    job_skills,
    result,
    match_category,
    recommendations,
    evaluation
)
