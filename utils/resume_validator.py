def is_resume(text):

    text = text.lower()

    resume_keywords = [
        "education",
        "skills",
        "experience",
        "projects",
        "internship",
        "certification",
        "objective",
        "summary",
        "work experience",
        "technical skills",
        "achievements",
        "email",
        "phone",
        "linkedin",
        "github"
    ]

    count = 0

    for word in resume_keywords:
        if word in text:
            count += 1

    return count >= 4