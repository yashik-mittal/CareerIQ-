
# Import all modules

from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills
from resume_processor.skill_categorizer import categorize_skills

from resume_processor.job_role_analyzer import (
    analyze_skill_gap,
    JOB_ROLES
)

from resume_processor.learning_recommender import recommend_learning

from resume_processor.profile_extractor import extract_candidate_profile


# STEP 1: Resume PDF path

pdf_path = "datasets/sample_resume.pdf"


# STEP 2: Extract resume text

resume_text = extract_text_from_pdf(pdf_path)


if not resume_text:

    print("Resume extraction failed.")

else:

    # STEP 3: Extract candidate profile

    profile = extract_candidate_profile(resume_text)

    print("\n========== CANDIDATE PROFILE ==========")

    print("Name:", profile["name"])
    print("Email:", profile["email"])
    print("Phone:", profile["phone"])

    print("\nEDUCATION")

    for item in profile["education"]:
        print("-", item)

    print("\nEXPERIENCE")

    for item in profile["experience"]:
        print("-", item)

    print("\nPROJECTS")

    for item in profile["projects"]:
        print("-", item)


    # STEP 4: Extract technical skills

    skills = extract_skills(resume_text)


    # STEP 5: Categorize skills

    categorized_skills = categorize_skills(skills)

    print("\n========== SKILL CATEGORIES ==========")

    for category, category_skills in categorized_skills.items():

        if category_skills:

            print("\n" + category)

            for skill in category_skills:
                print("-", skill)


    # STEP 6: Select job role

    print("\n========== AVAILABLE JOB ROLES ==========")

    for role in JOB_ROLES:
        print("-", role)

    selected_role = input(
        "\nEnter your desired job role: "
    ).strip()


    # STEP 7: Analyze skill gaps

    try:

        result = analyze_skill_gap(skills, selected_role)

        print("\n========== SKILL GAP ANALYSIS ==========")

        print("Selected Role:", result["job_role"])

        print("\nMATCHED SKILLS")

        for skill in result["matched_skills"]:
            print("-", skill)

        print("\nMISSING SKILLS")

        for skill in result["missing_skills"]:
            print("-", skill)

        print(
            "\nSkill Coverage:",
            result["coverage_percentage"],
            "%"
        )


        # STEP 8: Learning recommendations

        recommendations = recommend_learning(
            result["missing_skills"]
        )

        print("\n========== LEARNING RECOMMENDATIONS ==========")

        if recommendations:

            for item in recommendations:

                print("\nSkill:", item["skill"])
                print("Priority:", item["priority"])
                print("Topics:", item["topics"])
                print("Duration:", item["duration"])

        else:

            print("No skill gaps found!")


    except ValueError as error:

        print("\nError:", error)
