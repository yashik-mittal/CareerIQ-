
from resume_processor.skill_extractor import extract_skills
from resume_processor.skill_context_analyzer import analyze_skill_context


CONTEXT_WEIGHTS = {
    "Practical Usage": 100,
    "Mentioned in Resume": 60,
    "Learning Interest": 40
}


def calculate_context_aware_match(resume_text, job_description):

    # STEP 1: Extract skills from resume and job description
    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    # STEP 2: Handle empty job requirements
    if not required_skills:
        return {
            "context_match_score": 0,
            "required_skills": [],
            "skill_details": [],
            "matched_skills": [],
            "missing_skills": []
        }

    # STEP 3: Analyze resume skill context
    skill_context = analyze_skill_context(
        resume_text,
        resume_skills
    )

    # STEP 4: Create a skill-context lookup
    context_lookup = {}

    for item in skill_context:
        context_lookup[item["skill"].lower()] = item

    skill_details = []
    matched_skills = []
    missing_skills = []

    total_score = 0

    # STEP 5: Score every required skill
    for skill in required_skills:

        skill_key = skill.lower()

        if skill_key in context_lookup:

            context = context_lookup[skill_key]["context"]

            score = CONTEXT_WEIGHTS.get(context, 0)

            matched_skills.append(skill)

            evidence = context_lookup[skill_key]["evidence"]

        else:

            context = "Not Found"
            score = 0
            missing_skills.append(skill)
            evidence = ""

        total_score += score

        skill_details.append({
            "skill": skill,
            "context": context,
            "score": score,
            "evidence": evidence
        })

    # STEP 6: Calculate final context-aware score
    final_score = round(
        total_score / len(required_skills),
        2
    )

    return {
        "context_match_score": final_score,
        "required_skills": required_skills,
        "skill_details": skill_details,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
