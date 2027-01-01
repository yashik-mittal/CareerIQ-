
from resume_processor.semantic_matcher import calculate_semantic_similarity


# Candidate resume text
resume_text = """
I have experience in Python programming,
data analysis, pandas, numpy, SQL,
machine learning and data visualization.

I have developed projects involving
predictive models and data processing.
"""


# Job description
job_description = """
We are looking for a Data Analyst.

Required skills include Python, SQL,
data visualization, machine learning,
data processing and statistical analysis.

Candidates should have experience
working with datasets and predictive models.
"""


# Calculate similarity
similarity = calculate_semantic_similarity(
    resume_text,
    job_description
)


print("\n========== SEMANTIC MATCHING ==========")

print("Similarity Percentage:", similarity, "%")


# Interpret result
if similarity >= 70:

    print("Result: High Text Similarity")

elif similarity >= 40:

    print("Result: Moderate Text Similarity")

else:

    print("Result: Low Text Similarity")
