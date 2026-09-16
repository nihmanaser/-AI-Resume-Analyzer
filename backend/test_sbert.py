from semantic_analyzer import calculate_semantic_similarity


resume = """
I am a machine learning engineer with experience in Python,
deep learning, NLP, TensorFlow and building predictive models.
"""

job_description = """
We are looking for an AI/ML engineer with experience in
Python, machine learning, deep learning and NLP.
"""


score = calculate_semantic_similarity(
    resume,
    job_description
)

print("Semantic Similarity:", score, "%")