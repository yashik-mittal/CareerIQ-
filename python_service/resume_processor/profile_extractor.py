
import re


def extract_candidate_profile(text):

    # Split resume into individual lines
    lines = [line.strip() for line in text.splitlines() if line.strip()]


    # 1. Extract candidate name
    # Assumption: first non-empty line contains the name

    name = lines[0] if lines else "Not Found"


    # 2. Extract email address

    email_match = re.search(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        text
    )

    email = email_match.group() if email_match else "Not Found"


    # 3. Extract phone number

    phone_match = re.search(
        r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)',
        text
    )

    phone = phone_match.group() if phone_match else "Not Found"


    # 4. Extract education details

    education_keywords = [
        "b.tech", "btech", "b.e.",
        "bachelor", "master", "m.tech",
        "mtech", "mba", "bca", "mca",
        "computer science", "degree", "diploma"
    ]

    education = []

    for line in lines:

        if any(keyword in line.lower() for keyword in education_keywords):

            education.append(line)


    # 5. Extract experience section

    experience = extract_section(
        lines,
        ["experience", "work experience",
         "professional experience", "internship"]
    )


    # 6. Extract projects section

    projects = extract_section(
        lines,
        ["projects", "academic projects",
         "personal projects"]
    )


    return {
        "name": name,
        "email": email,
        "phone": phone,
        "education": education,
        "experience": experience,
        "projects": projects
    }


# Helper function to extract resume sections

def extract_section(lines, section_names):

    content = []
    inside_section = False

    all_headings = [
        "education", "experience", "work experience",
        "professional experience", "internship",
        "projects", "academic projects",
        "personal projects", "technical skills",
        "skills", "certifications", "achievements"
    ]

    for line in lines:

        cleaned_line = line.strip().lower().rstrip(":")

        if cleaned_line in section_names:

            inside_section = True
            continue

        if inside_section:

            if cleaned_line in all_headings:
                break

            content.append(line)

    return content


# Independent testing

if __name__ == "__main__":

    sample_text = """
    Rahul Sharma

    Email: rahul@example.com
    Phone: +91 9876543210

    Education:
    B.Tech Computer Science

    Technical Skills:
    Python
    Java
    SQL

    Experience:
    Python Developer Intern at ABC Company

    Projects:
    Career Intelligence Platform
    E-commerce Analysis
    """

    profile = extract_candidate_profile(sample_text)


    print("\n========== CANDIDATE PROFILE ==========")

    print("\nName:", profile["name"])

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
