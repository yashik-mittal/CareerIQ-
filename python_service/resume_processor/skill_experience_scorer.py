
def calculate_skill_experience_scores(skill_context):

    scored_skills = []

    context_scores = {
        "Practical Usage": 100,
        "Learning Interest": 40,
        "Mentioned in Resume": 60
    }

    for item in skill_context:

        skill = item["skill"]
        context = item["context"]

        score = context_scores.get(context, 0)

        scored_skills.append({
            "skill": skill,
            "context": context,
            "experience_score": score,
            "evidence": item["evidence"]
        })

    return scored_skills
