
from resume_processor.job_config import (
    get_available_roles,
    get_job_description
)


# STEP 1: Display available job roles
roles = get_available_roles()

print("\nAVAILABLE JOB ROLES")

for index, role in enumerate(roles, start=1):
    print(index, ".", role)


# STEP 2: Select a job role
selected_role = "Data Analyst"

print("\nSELECTED ROLE:", selected_role)


# STEP 3: Get job description
job_description = get_job_description(selected_role)

print("\nJOB DESCRIPTION")
print(job_description)


# STEP 4: Test invalid role
invalid_role = get_job_description("Doctor")

print("\nINVALID ROLE RESULT:", invalid_role)
