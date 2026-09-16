from fastapi import FastAPI, UploadFile, File, Form
import fitz
from fastapi.middleware.cors import CORSMiddleware
from analyzer import (
    compare_skills,
    calculate_ats_score
)

from llm_recommender import generate_recommendations
from semantic_analyzer import calculate_semantic_similarity

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Home
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "AI Resume Analyzer API is running!"
    }


# --------------------------------------------------
# Resume Analysis
# --------------------------------------------------

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    # ----------------------------------------------
    # Read PDF
    # ----------------------------------------------

    pdf_bytes = await resume.read()


    # ----------------------------------------------
    # Open PDF
    # ----------------------------------------------

    pdf = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )


    # ----------------------------------------------
    # Extract resume text
    # ----------------------------------------------

    resume_text = ""

    for page in pdf:

        resume_text += page.get_text()

    pdf.close()


    # ----------------------------------------------
    # Analyze skills
    # ----------------------------------------------

    analysis = compare_skills(
        resume_text,
        job_description
    )


    # ----------------------------------------------
    # Calculate ATS score
    # ----------------------------------------------

    ats_score = float(calculate_ats_score(
    resume_text,
    job_description,
    analysis["skill_match"]
    ))

    semantic_score = float(calculate_semantic_similarity(
    resume_text,
    job_description
    ))

    skill_match = float(analysis["skill_match"])


    # ----------------------------------------------
    # Generate AI recommendations
    # ----------------------------------------------

    recommendations = generate_recommendations(
     resume_text=resume_text,
     job_description=job_description,
     matched_skills=analysis["matched_skills"],
     missing_skills=analysis["missing_skills"],
     ats_score=ats_score,
     resume_skills=analysis["resume_skills"],
     job_skills=analysis["job_skills"],
     semantic_score=semantic_score
     )


    # ----------------------------------------------
    # Return results
    # ----------------------------------------------

    return {

    "filename": resume.filename,

    "ats_score": ats_score,

    "skill_match": skill_match,

    "semantic_similarity": semantic_score,

    "matched_skills": analysis["matched_skills"],

    "missing_skills": analysis["missing_skills"],

    "resume_skills": analysis["resume_skills"],

    "job_skills": analysis["job_skills"],

    "ai_recommendations": recommendations
}