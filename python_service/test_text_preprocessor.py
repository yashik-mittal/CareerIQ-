
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.text_preprocessor import clean_resume_text


# STEP 1: Extract original resume text
resume_path = "datasets/sample_resume.pdf"

original_text = extract_text_from_pdf(resume_path)


# STEP 2: Clean resume text
cleaned_text = clean_resume_text(original_text)


# STEP 3: Display original text
print("\n========== ORIGINAL RESUME TEXT ==========")

print(original_text[:1000])


# STEP 4: Display cleaned text
print("\n========== CLEANED RESUME TEXT ==========")

print(cleaned_text[:1000])


# STEP 5: Compare text lengths
print("\n========== TEXT COMPARISON ==========")

print("Original Characters:", len(original_text))

print("Cleaned Characters:", len(cleaned_text))
