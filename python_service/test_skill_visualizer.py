
from resume_processor.candidate_skill_profile import generate_candidate_skill_profile

from resume_processor.skill_visualizer import visualize_skill_profile


# STEP 1: Resume path
resume_path = "datasets/sample_resume.pdf"


# STEP 2: Generate candidate profile
profile = generate_candidate_skill_profile(resume_path)


# STEP 3: Get statistics
statistics = profile["statistics"]


# STEP 4: Generate visualizations
visualize_skill_profile(statistics)
