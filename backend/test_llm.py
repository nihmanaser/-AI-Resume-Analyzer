from llm_recommender import generate_recommendations


resume = """
Python developer with experience in Python, SQL, machine learning,
TensorFlow and React.js. Built machine learning projects and worked
on frontend development.
"""

job_description = """
We are looking for an AI/ML Engineer with experience in Python,
machine learning, deep learning, SQL, PyTorch, NLP and Docker.
"""

matched_skills = [
    "python",
    "machine learning",
    "sql"
]

missing_skills = [
    "pytorch",
    "nlp",
    "docker"
]

result = generate_recommendations(
    resume_text=resume,
    job_description=job_description,
    matched_skills=matched_skills,
    missing_skills=missing_skills,
    ats_score=73,
    semantic_score=0.81
)

print(result)