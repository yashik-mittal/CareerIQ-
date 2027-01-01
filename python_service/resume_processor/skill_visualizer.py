
import matplotlib.pyplot as plt
import seaborn as sns


def visualize_skill_profile(statistics):

    category_counts = statistics["category_counts"]

    # Check whether skills are available
    if not category_counts:

        print("No skills available for visualization.")

        return

    # Prepare data
    categories = list(category_counts.keys())

    counts = list(category_counts.values())

    # Set visualization style
    sns.set_theme(style="whitegrid")

    # Create two charts
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # CHART 1: Category distribution
    axes[0].pie(
        counts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90
    )

    axes[0].set_title("Candidate Skill Distribution")

    # CHART 2: Category-wise skill count
    sns.barplot(
        x=counts,
        y=categories,
        ax=axes[1]
    )

    axes[1].set_title("Skills per Category")

    axes[1].set_xlabel("Number of Skills")

    axes[1].set_ylabel("Skill Category")

    # Adjust layout
    plt.tight_layout()

    # Save chart
    plt.savefig("candidate_skill_analysis.png", dpi=300)

    # Display charts
    plt.show()

    print("\nChart saved as candidate_skill_analysis.png")
