
from resume_processor.learning_recommender import recommend_learning


def analyze_skill_gaps(missing_skills):

    # STEP 1: Check missing skills
    if not missing_skills:

        return {
            "total_missing_skills": 0,
            "high_priority": [],
            "medium_priority": [],
            "low_priority": [],
            "learning_plan": []
        }

    # STEP 2: Generate learning recommendations
    learning_plan = recommend_learning(missing_skills)

    # STEP 3: Create priority groups
    high_priority = []

    medium_priority = []

    low_priority = []

    for recommendation in learning_plan:

        priority = recommendation["priority"].lower()

        if priority == "high":

            high_priority.append(recommendation)

        elif priority == "medium":

            medium_priority.append(recommendation)

        else:

            low_priority.append(recommendation)

    # STEP 4: Return complete skill gap report
    return {

        "total_missing_skills": len(missing_skills),

        "high_priority": high_priority,

        "medium_priority": medium_priority,

        "low_priority": low_priority,

        "learning_plan": learning_plan

    }
