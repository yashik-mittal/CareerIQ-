
import re

EXPERIENCE_KEYWORDS = [
    "developed",
    "built",
    "implemented",
    "created",
    "worked with",
    "used",
    "designed",
    "analyzed",
    "managed",
    "integrated"
]

LEARNING_KEYWORDS = [
    "interested in learning",
    "currently learning",
    "learning",
    "want to learn",
    "beginner in",
    "familiar with"
]


def analyze_skill_context(text, skills):

    text = text.lower()

    results = []

    for skill in skills:

        skill_lower = skill.lower()

        # Find sentences containing this skill
        sentences = re.split(r'(?<=[.!?])\s+|\n+', text)

        experience_found = False
        learning_found = False
        matched_sentence = ""

        for sentence in sentences:

            if skill_lower not in sentence:
                continue

            matched_sentence = sentence.strip()

            if any(word in sentence for word in LEARNING_KEYWORDS):
                learning_found = True

            elif any(word in sentence for word in EXPERIENCE_KEYWORDS):
                experience_found = True

        if experience_found:
            context = "Practical Usage"

        elif learning_found:
            context = "Learning Interest"

        else:
            context = "Mentioned in Resume"

        results.append({
            "skill": skill,
            "context": context,
            "evidence": matched_sentence
        })

    return results
