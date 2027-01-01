
def generate_skill_statistics(categorized_skills):

    # Calculate total skills
    total_skills = sum(
        len(skills)
        for skills in categorized_skills.values()
    )

    # Calculate count in each category
    category_counts = {}

    for category, skills in categorized_skills.items():

        category_counts[category] = len(skills)

    # Find category with maximum skills
    if category_counts:

        strongest_category = max(
            category_counts,
            key=category_counts.get
        )

    else:

        strongest_category = "No Skills Found"

    # Calculate category percentages
    category_percentages = {}

    for category, count in category_counts.items():

        if total_skills > 0:

            percentage = (count / total_skills) * 100

        else:

            percentage = 0

        category_percentages[category] = round(
            percentage,
            2
        )

    return {
        "total_skills": total_skills,
        "category_counts": category_counts,
        "category_percentages": category_percentages,
        "strongest_category": strongest_category
    }
