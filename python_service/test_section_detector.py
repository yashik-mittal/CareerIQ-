
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.text_preprocessor import clean_resume_text

from resume_processor.section_detector import detect_resume_sections


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Clean resume text
cleaned_text = clean_resume_text(resume_text)


# STEP 3: Detect sections
sections = detect_resume_sections(cleaned_text)


# STEP 4: Display detected sections
print("\n========== DETECTED RESUME SECTIONS ==========")

if sections:

    for section, content in sections.items():

        print("\nSECTION:", section)

        print("------------------------------")

        print(content)

else:

    print("No recognized resume sections found.")


# STEP 5: Display section count
print("\nTOTAL DETECTED SECTIONS:", len(sections))
