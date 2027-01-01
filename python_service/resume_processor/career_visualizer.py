
import matplotlib.pyplot as plt
import seaborn as sns


def visualize_career_recommendations(recommendations):

    if not recommendations:
        print("No career recommendations available.")
        return

    # Prepare data
    job_roles = [
        item["job_role"]
        for item in recommendations
    ]

    final_scores = [
        item["final_score"]
        for item in recommendations
    ]

    # Chart 1: Career Match Score Comparison
    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=final_scores,
        y=job_roles
    )

    plt.title("Career Match Score Comparison")
    plt.xlabel("Final Match Score (%)")
    plt.ylabel("Job Role")
    plt.xlim(0, 100)

    plt.tight_layout()

    plt.savefig("career_match_comparison.png")

    plt.show()

    # Chart 2: Matching Component Comparison
    component_data = []

    for item in recommendations:

        component_data.append({
            "Job Role": item["job_role"],
            "Component": "Skill Match",
            "Score": item["skill_score"]
        })

        component_data.append({
            "Job Role": item["job_role"],
            "Component": "TF-IDF Similarity",
            "Score": item["semantic_score"]
        })

        component_data.append({
            "Job Role": item["job_role"],
            "Component": "Context Match",
            "Score": item["context_score"]
        })

    import pandas as pd

    df = pd.DataFrame(component_data)

    plt.figure(figsize=(11, 6))

    sns.barplot(
        data=df,
        x="Job Role",
        y="Score",
        hue="Component"
    )

    plt.title("Career Matching Component Comparison")
    plt.xlabel("Job Role")
    plt.ylabel("Score (%)")
    plt.ylim(0, 100)

    plt.xticks(rotation=15)

    plt.tight_layout()

    plt.savefig("career_component_comparison.png")

    plt.show()

    print("\nCareer visualizations generated successfully.")

    print("Saved: career_match_comparison.png")
    print("Saved: career_component_comparison.png")
