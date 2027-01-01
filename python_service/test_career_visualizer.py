
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills
from resume_processor.career_recommender import recommend_career
from resume_processor.career_visualizer import (
    visualize_career_recommendations
)


resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)

resume_skills = extract_skills(resume_text)


result = recommend_career(
    resume_text,
    resume_skills
)


recommendations = result["recommendations"]


print("\nGenerating Career Visualizations...")

visualize_career_recommendations(recommendations)
