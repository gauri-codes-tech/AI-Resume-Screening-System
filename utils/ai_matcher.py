
from functools import lru_cache

from sentence_transformers import SentenceTransformer
from utils.matcher import extract_job_skills


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_ai_model():
    """Load the pretrained AI model once."""
    return SentenceTransformer(MODEL_NAME)


def calculate_semantic_similarity(resume_text, job_description):
    """Compare resume and job description using AI embeddings."""

    if not resume_text.strip() or not job_description.strip():
        return 0

    model = load_ai_model()

    embeddings = model.encode(
        [resume_text, job_description],
        normalize_embeddings=True
    )

    similarity = float(embeddings[0] @ embeddings[1])

    return round(max(0, min(100, similarity * 100)))


def analyze_resume_with_ai(resume_text, resume_skills, job_description):
    """Calculate a hybrid AI and skill-based matching score."""

    semantic_score = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    required_skills = extract_job_skills(job_description)

    normalized_resume_skills = {
        skill.lower() for skill in resume_skills
    }

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in normalized_resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in normalized_resume_skills
    ]

    if required_skills:
        skill_score = round(
            len(matched_skills) / len(required_skills) * 100
        )

        final_score = round(
            (semantic_score * 0.70) +
            (skill_score * 0.30)
        )
    else:
        skill_score = None
        final_score = semantic_score

    return {
        "final_score": final_score,
        "semantic_score": semantic_score,
        "skill_score": skill_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
