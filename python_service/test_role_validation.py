
from resume_processor.job_config import (
    get_available_roles,
    get_job_description,
    validate_job_role,
    get_role_skill_count
)

from resume_processor.skill_extractor import extract_skills


# STEP 1: Get available roles
roles = get_available_roles()

print("\nAVAILABLE JOB ROLES")

for role in roles:
    print("-", role)


# STEP 2: Test valid role
selected_role = "Java Developer"

print("\nSELECTED ROLE:", selected_role)

if validate_job_role(selected_role):

    print("Valid job role!")

    # Get job description
    description = get_job_description(selected_role)

    # Extract required skills
    job_skills = extract_skills(description)

    print("\nREQUIRED SKILLS:")
    for skill in job_skills:
        print("-", skill)

    # Count required skills
    total_skills = get_role_skill_count(job_skills)

    print("\nTOTAL REQUIRED SKILLS:", total_skills)

else:
    print("Invalid job role!")


# STEP 3: Test invalid role
invalid_role = "Doctor"

print("\nINVALID ROLE TEST:")

if validate_job_role(invalid_role):
    print("Valid job role!")
else:
    print("Invalid job role!")
