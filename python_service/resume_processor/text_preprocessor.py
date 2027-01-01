
import re


def clean_resume_text(text):

    # STEP 1: Replace different bullet symbols with a standard hyphen
    text = re.sub(r"[•●▪◦]", "-", text)

    # STEP 2: Remove extra spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # STEP 3: Remove spaces at the beginning and end of each line
    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    text = "\n".join(lines)

    # STEP 4: Replace multiple blank lines with one blank line
    text = re.sub(r"\n{3,}", "\n\n", text)

    # STEP 5: Remove unnecessary spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    return text.strip()
