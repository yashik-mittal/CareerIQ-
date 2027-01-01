
import re


# Supported resume section headings
SECTION_ALIASES = {

    "Education": [
        "education",
        "academic background",
        "educational qualifications",
        "qualification"
    ],

    "Technical Skills": [
        "technical skills",
        "skills",
        "technical expertise",
        "core competencies"
    ],

    "Work Experience": [
        "work experience",
        "professional experience",
        "employment history",
        "experience",
        "internship"
    ],

    "Projects": [
        "projects",
        "academic projects",
        "personal projects",
        "project experience"
    ],

    "Certifications": [
        "certifications",
        "certificates",
        "courses",
        "professional certifications"
    ],

    "Achievements": [
        "achievements",
        "awards",
        "honors",
        "accomplishments"
    ]
}


def normalize_heading(line):

    # Convert to lowercase
    line = line.lower().strip()

    # Remove numbering and common heading symbols
    line = re.sub(r"^[\d.\-\s]+", "", line)

    # Remove trailing punctuation
    line = re.sub(r"[:\-]+$", "", line)

    return line.strip()


def detect_resume_sections(text):

    sections = {}

    current_section = None

    for line in text.splitlines():

        normalized_line = normalize_heading(line)

        detected_section = None

        # Check whether line matches a known heading
        for section, aliases in SECTION_ALIASES.items():

            if normalized_line in aliases:

                detected_section = section

                break

        if detected_section:

            current_section = detected_section

            sections[current_section] = []

        elif current_section and line.strip():

            sections[current_section].append(line.strip())

    # Convert collected lines into strings
    for section in sections:

        sections[section] = "\n".join(sections[section])

    return sections
