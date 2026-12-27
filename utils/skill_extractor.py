from utils.skill_database import DOMAIN_SKILLS

def extract_skills(text):

    text = text.lower()

    detected = []

    detected_domain = "General"

    max_count = 0

    for domain, skills in DOMAIN_SKILLS.items():

        found = []

        for skill in skills:

            if skill.lower() in text:
                found.append(skill)

        if len(found) > max_count:

            max_count = len(found)

            detected_domain = domain

            detected = found

    return detected_domain, list(set(detected))