from utils.skill_database import DOMAIN_SKILLS

def extract_job_skills(job_description):

    job_description = job_description.lower()

    required_skills = []

    for domain, skills in DOMAIN_SKILLS.items():

        for skill in skills:

            if skill.lower() in job_description:
                required_skills.append(skill)

    return list(set(required_skills))


def compare_skills(resume_skills, job_description):

    required_skills = extract_job_skills(job_description)

    matched = []

    missing = []

    for skill in required_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)

    if len(required_skills) == 0:
        score = 0

    else:

        score = round((len(matched) / len(required_skills)) * 100)

    return score, matched, missing