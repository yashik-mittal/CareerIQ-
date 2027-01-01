
# Learning Recommendation Database

LEARNING_RESOURCES = {

    "excel": {
        "priority": "High",
        "topics": "Formulas, Pivot Tables, VLOOKUP, Data Cleaning",
        "duration": "2-3 weeks"
    },

    "power bi": {
        "priority": "High",
        "topics": "Power Query, Data Modeling, DAX, Dashboards",
        "duration": "3-4 weeks"
    },

    "statistics": {
        "priority": "Medium",
        "topics": "Probability, Hypothesis Testing, Descriptive Statistics",
        "duration": "3-4 weeks"
    },

    "tableau": {
        "priority": "Medium",
        "topics": "Charts, Visualizations, Interactive Dashboards",
        "duration": "2-3 weeks"
    },

    "sql": {
        "priority": "High",
        "topics": "Joins, Subqueries, Group By, Window Functions",
        "duration": "2-3 weeks"
    },

    "python": {
        "priority": "High",
        "topics": "Python Fundamentals, Functions, OOP",
        "duration": "3-4 weeks"
    },

    "machine learning": {
        "priority": "High",
        "topics": "Regression, Classification, Model Evaluation",
        "duration": "4-6 weeks"
    },

    "seaborn": {
    "priority": "Medium",
    "topics": "Data Visualization, Statistical Plots, Heatmaps, Boxplots, Pairplots",
    "duration": "1-2 weeks"
    },

    "java": {
        "priority": "High",
        "topics": "OOP, Collections, Exception Handling, DSA",
        "duration": "4-6 weeks"
    },

    "git": {
        "priority": "Medium",
        "topics": "Git Basics, Branching, Merging, GitHub",
        "duration": "1 week"
    }

}


# Recommendation Function

def recommend_learning(missing_skills):

    recommendations = []

    for skill in missing_skills:

        skill_key = skill.strip().lower()

        if skill_key in LEARNING_RESOURCES:

            details = LEARNING_RESOURCES[skill_key]

            recommendation = {
                "skill": skill,
                "priority": details["priority"],
                "topics": details["topics"],
                "duration": details["duration"]
            }

            recommendations.append(recommendation)

        else:

            recommendations.append({
                "skill": skill,
                "priority": "Not assigned",
                "topics": "Explore the fundamentals of this skill",
                "duration": "To be determined"
            })

    return recommendations


# Independent Testing

if __name__ == "__main__":

    missing_skills = [
        "Excel",
        "Power BI",
        "Statistics",
        "Tableau"
    ]

    results = recommend_learning(missing_skills)

    print("\n========== LEARNING RECOMMENDATIONS ==========")

    for item in results:

        print("\nSkill:", item["skill"])

        print("Priority:", item["priority"])

        print("Topics:", item["topics"])

        print("Estimated Duration:", item["duration"])
