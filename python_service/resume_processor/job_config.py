
JOB_DESCRIPTIONS = {

    "Data Analyst": """
    We are hiring a Data Analyst.

    Requirements:
    - Python
    - SQL
    - Pandas
    - NumPy
    - Statistics
    - Excel
    - Power BI
    - Matplotlib
    - Seaborn
    """,

    "Java Developer": """
    We are hiring a Java Developer.

    Requirements:
    - Java
    - OOP
    - Data Structures
    - Algorithms
    - SQL
    - MySQL
    - Spring Boot
    - JDBC
    - Git
    """,

    "Machine Learning Engineer": """
    We are hiring a Machine Learning Engineer.

    Requirements:
    - Python
    - NumPy
    - Pandas
    - Machine Learning
    - Deep Learning
    - Scikit-learn
    - Statistics
    - Data Visualization
    """
}


def get_available_roles():
    return list(JOB_DESCRIPTIONS.keys())


def get_job_description(job_role):
    return JOB_DESCRIPTIONS.get(job_role)


def validate_job_role(job_role):
    return job_role in JOB_DESCRIPTIONS


def get_role_skill_count(job_skills):

    return len(job_skills)
