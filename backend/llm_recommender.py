import ollama
import json


def generate_recommendations(
    resume_text,
    job_description,
    matched_skills,
    missing_skills,
    ats_score,
    resume_skills,
    job_skills,
    semantic_score=None
):

    prompt = f"""
You are an expert resume reviewer.

Analyze the candidate's resume ONLY using the information provided below.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

ATS SCORE:
{ats_score}/100

MATCHED SKILLS IDENTIFIED BY THE ANALYZER:
{", ".join(matched_skills) if matched_skills else "None"}

MISSING SKILLS IDENTIFIED BY THE ANALYZER:
{", ".join(missing_skills) if missing_skills else "None"}

ALL SKILLS FOUND IN THE RESUME:
{json.dumps(resume_skills)}

ALL SKILLS FOUND IN THE JOB DESCRIPTION:
{json.dumps(job_skills)}
"""

    if semantic_score is not None:
        prompt += f"""

SBERT SEMANTIC SIMILARITY:
{semantic_score}
"""

    prompt += """

Your task is to generate useful resume improvement recommendations.

IMPORTANT RULES:

1. Do NOT invent skills, experience, projects, certifications, or achievements.
2. Do NOT say that a skill is missing if it appears anywhere in ALL SKILLS FOUND IN THE RESUME.
3. Treat MISSING SKILLS IDENTIFIED BY THE ANALYZER as the authoritative list of missing skills.
4. If MISSING SKILLS IDENTIFIED BY THE ANALYZER is "None", do NOT create additional missing skills.
5. Do NOT contradict the ATS score or skill matching results.
6. Recommendations should focus on improving the resume, not falsely adding qualifications.
7. If the candidate already has a technology such as TensorFlow, do not recommend learning TensorFlow.
8. Distinguish between "missing skills" and "areas where the resume could provide stronger evidence".
9. Keep the recommendations specific to the job description.

Return ONLY valid JSON.

Use exactly this structure:

{
    "summary": "Short overall assessment",
    "strengths": [
        "strength 1",
        "strength 2",
        "strength 3"
    ],
    "skill_gaps": [
        "skill gap 1"
    ],
    "recommendations": [
        "specific recommendation 1",
        "specific recommendation 2",
        "specific recommendation 3",
        "specific recommendation 4"
    ]
}
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    result = response["message"]["content"].strip()

    try:
        recommendations = json.loads(result)

        # Make sure the LLM cannot override the analyzer's
        # authoritative missing-skills list.
        recommendations["skill_gaps"] = missing_skills

        return recommendations

    except json.JSONDecodeError:

        return {
            "summary": result,
            "strengths": [],
            "skill_gaps": missing_skills,
            "recommendations": []
        }