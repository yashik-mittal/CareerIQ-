
# ==========================================================
# CAREERIQ - LEARNING RECOMMENDATION DATABASE
# ==========================================================

LEARNING_RESOURCES = {

    # ------------------------------------------------------
    # DATA ANALYST SKILLS
    # ------------------------------------------------------

    "excel": {
        "priority": "High",
        "topics": "Formulas, Pivot Tables, VLOOKUP, XLOOKUP, Data Cleaning",
        "duration": "2-3 weeks"
    },

    "power bi": {
        "priority": "High",
        "topics": "Power Query, Data Modeling, DAX, Interactive Dashboards",
        "duration": "3-4 weeks"
    },

    "statistics": {
        "priority": "High",
        "topics": "Probability, Hypothesis Testing, Descriptive Statistics, Correlation",
        "duration": "3-4 weeks"
    },

    "tableau": {
        "priority": "Medium",
        "topics": "Charts, Visualizations, Calculated Fields, Interactive Dashboards",
        "duration": "2-3 weeks"
    },

    "sql": {
        "priority": "High",
        "topics": "Joins, Subqueries, Group By, Window Functions, CTEs",
        "duration": "2-3 weeks"
    },

    "python": {
        "priority": "High",
        "topics": "Python Fundamentals, Functions, OOP, File Handling",
        "duration": "3-4 weeks"
    },

    "pandas": {
        "priority": "High",
        "topics": "DataFrames, Data Cleaning, GroupBy, Merging, Data Analysis",
        "duration": "2 weeks"
    },

    "numpy": {
        "priority": "Medium",
        "topics": "Arrays, Indexing, Broadcasting, Mathematical Operations",
        "duration": "1-2 weeks"
    },

    "matplotlib": {
        "priority": "Medium",
        "topics": "Line Charts, Bar Charts, Histograms, Subplots, Customization",
        "duration": "1-2 weeks"
    },

    "seaborn": {
        "priority": "Medium",
        "topics": "Statistical Plots, Heatmaps, Boxplots, Pairplots",
        "duration": "1-2 weeks"
    },

    "data visualization": {
        "priority": "High",
        "topics": "Chart Selection, Visual Storytelling, Dashboard Design, KPIs",
        "duration": "2-3 weeks"
    },

    # ------------------------------------------------------
    # JAVA DEVELOPER SKILLS
    # ------------------------------------------------------

    "java": {
        "priority": "High",
        "topics": "OOP, Collections, Exception Handling, Generics, Multithreading",
        "duration": "4-6 weeks"
    },

    "oop": {
        "priority": "High",
        "topics": "Encapsulation, Inheritance, Polymorphism, Abstraction",
        "duration": "2 weeks"
    },

    "object oriented programming": {
        "priority": "High",
        "topics": "Classes, Objects, Inheritance, Interfaces, Polymorphism",
        "duration": "2-3 weeks"
    },

    "data structures": {
        "priority": "High",
        "topics": "Arrays, Linked Lists, Stacks, Queues, Trees, HashMaps",
        "duration": "4-5 weeks"
    },

    "algorithms": {
        "priority": "High",
        "topics": "Searching, Sorting, Recursion, Two Pointers, Binary Search",
        "duration": "4-5 weeks"
    },

    "dsa": {
        "priority": "High",
        "topics": "Arrays, Strings, Linked Lists, Trees, Graphs, Dynamic Programming",
        "duration": "6-8 weeks"
    },

    "jdbc": {
        "priority": "High",
        "topics": "Database Connections, PreparedStatement, ResultSet, CRUD Operations",
        "duration": "1-2 weeks"
    },

    "mysql": {
        "priority": "High",
        "topics": "Database Design, Joins, Indexes, Transactions, Query Optimization",
        "duration": "2-3 weeks"
    },

    "spring boot": {
        "priority": "High",
        "topics": "REST APIs, Dependency Injection, Spring Data JPA, Spring Security",
        "duration": "4-5 weeks"
    },

    "git": {
        "priority": "Medium",
        "topics": "Git Basics, Branching, Merging, GitHub, Pull Requests",
        "duration": "1 week"
    },

    # ------------------------------------------------------
    # MACHINE LEARNING ENGINEER SKILLS
    # ------------------------------------------------------

    "machine learning": {
        "priority": "High",
        "topics": "Regression, Classification, Clustering, Model Evaluation",
        "duration": "4-6 weeks"
    },

    "deep learning": {
        "priority": "High",
        "topics": "Neural Networks, Backpropagation, CNN, RNN, Transformers",
        "duration": "6-8 weeks"
    },

    "scikit-learn": {
        "priority": "High",
        "topics": "Preprocessing, Model Training, Pipelines, Cross Validation",
        "duration": "2-3 weeks"
    },

    "tensorflow": {
        "priority": "High",
        "topics": "Tensors, Neural Networks, Keras, Model Training",
        "duration": "4-5 weeks"
    },

    "pytorch": {
        "priority": "High",
        "topics": "Tensors, Autograd, Neural Networks, Training Loops",
        "duration": "4-5 weeks"
    },

    "data preprocessing": {
        "priority": "High",
        "topics": "Missing Values, Encoding, Scaling, Feature Engineering",
        "duration": "2-3 weeks"
    },

    "feature engineering": {
        "priority": "High",
        "topics": "Feature Selection, Transformation, Encoding, Scaling",
        "duration": "2-3 weeks"
    },

    "probability": {
        "priority": "Medium",
        "topics": "Conditional Probability, Bayes Theorem, Random Variables",
        "duration": "2 weeks"
    },

    "linear algebra": {
        "priority": "Medium",
        "topics": "Vectors, Matrices, Eigenvalues, Matrix Operations",
        "duration": "2-3 weeks"
    },

    "data structures and algorithms": {
        "priority": "High",
        "topics": "Arrays, Hashing, Trees, Graphs, Sorting, Searching",
        "duration": "4-6 weeks"
    },

    "model evaluation": {
        "priority": "High",
        "topics": "Accuracy, Precision, Recall, F1 Score, ROC-AUC",
        "duration": "1-2 weeks"
    },

    "data visualization": {
        "priority": "High",
        "topics": "Matplotlib, Seaborn, Statistical Charts, Visual Analysis",
        "duration": "2-3 weeks"
    }

}


# ==========================================================
# RECOMMENDATION FUNCTION
# ==========================================================

def recommend_learning(missing_skills):

    recommendations = []

    for skill in missing_skills:

        skill_key = str(skill).strip().lower()

        if skill_key in LEARNING_RESOURCES:

            details = LEARNING_RESOURCES[skill_key]

            recommendation = {
                "skill": skill,
                "priority": details["priority"],
                "topics": details["topics"],
                "duration": details["duration"]
            }

        else:

            recommendation = {
                "skill": skill,
                "priority": "Medium",
                "topics": (
                    f"{skill}: Fundamentals, Practical Exercises, "
                    "Real-World Applications"
                ),
                "duration": "1-2 weeks"
            }

        recommendations.append(recommendation)

    return recommendations


# ==========================================================
# INDEPENDENT TESTING
# ==========================================================

if __name__ == "__main__":

    missing_skills = [
        "Excel",
        "Power BI",
        "Statistics",
        "Tableau",
        "Algorithms",
        "Data Structures",
        "Spring Boot",
        "Deep Learning",
        "Scikit-learn"
    ]

    results = recommend_learning(missing_skills)

    print("\n========== CAREERIQ LEARNING RECOMMENDATIONS ==========")

    for item in results:

        print("\nSkill:", item["skill"])

        print("Priority:", item["priority"])

        print("Topics:", item["topics"])

        print("Estimated Duration:", item["duration"])

    print("\nTotal Recommendations:", len(results))
