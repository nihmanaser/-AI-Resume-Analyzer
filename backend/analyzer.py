import json
import re
from pathlib import Path


# --------------------------------------------------
# Load skill database
# --------------------------------------------------

def load_skills():

    skills_path = Path(__file__).parent / "data" / "skills.json"

    with open(skills_path, "r", encoding="utf-8") as file:
        return json.load(file)


# --------------------------------------------------
# Normalize text
# --------------------------------------------------

def normalize_text(text):

    text = text.lower()

    # Replace common separators with spaces
    text = text.replace("/", " ")
    text = text.replace("-", " ")

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text


# --------------------------------------------------
# Extract skills from text
# --------------------------------------------------

def extract_skills(text):

    text = normalize_text(text)

    skills_data = load_skills()

    found_skills = {}

    for category, skills in skills_data.items():

        found_skills[category] = []

        for skill in skills:

            skill_normalized = normalize_text(skill)

            # Search for the skill
            pattern = r"(?<!\w)" + re.escape(skill_normalized) + r"(?!\w)"

            if re.search(pattern, text):

                found_skills[category].append(skill)

    return found_skills


# --------------------------------------------------
# Flatten skill dictionary
# --------------------------------------------------

def flatten_skills(skill_dictionary):

    skills = []

    for category, category_skills in skill_dictionary.items():

        skills.extend(category_skills)

    return set(skills)


# --------------------------------------------------
# Compare resume and job description
# --------------------------------------------------

def compare_skills(resume_text, job_description):

    resume_skills_by_category = extract_skills(
        resume_text
    )

    jd_skills_by_category = extract_skills(
        job_description
    )

    resume_skills = flatten_skills(
        resume_skills_by_category
    )

    jd_skills = flatten_skills(
        jd_skills_by_category
    )

    matched_skills = resume_skills.intersection(
        jd_skills
    )

    missing_skills = jd_skills - resume_skills

    # Calculate skill match percentage

    if len(jd_skills) == 0:

        skill_match_percentage = 0

    else:

        skill_match_percentage = round(
            (len(matched_skills) / len(jd_skills)) * 100
        )

    return {
        "resume_skills": resume_skills_by_category,
        "job_skills": jd_skills_by_category,
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "skill_match": skill_match_percentage
    }


# --------------------------------------------------
# Calculate basic ATS score
# --------------------------------------------------

def calculate_ats_score(
    resume_text,
    job_description,
    skill_match
):

    resume_text_lower = resume_text.lower()

    score = 0

    # ----------------------------------------------
    # Skill matching - 50 points
    # ----------------------------------------------

    score += skill_match * 0.50

    # ----------------------------------------------
    # Resume sections - 30 points
    # ----------------------------------------------

    sections = {
        "education": [
            "education",
            "university",
            "college"
        ],

        "experience": [
            "experience",
            "internship",
            "intern"
        ],

        "projects": [
            "projects",
            "project"
        ],

        "skills": [
            "technical skills",
            "skills"
        ]
    }

    section_points = 0

    for keywords in sections.values():

        if any(
            keyword in resume_text_lower
            for keyword in keywords
        ):

            section_points += 7.5

    score += section_points

    # ----------------------------------------------
    # Resume length - 10 points
    # ----------------------------------------------

    word_count = len(
        resume_text.split()
    )

    if 300 <= word_count <= 900:

        score += 10

    elif 200 <= word_count < 300:

        score += 7

    elif word_count > 900:

        score += 5

    # ----------------------------------------------
    # Contact information - 10 points
    # ----------------------------------------------

    email_exists = re.search(
        r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
        resume_text
    )

    phone_exists = re.search(
        r"\b\d{10}\b",
        resume_text
    )

    if email_exists:

        score += 5

    if phone_exists:

        score += 5

    return round(
        min(score, 100)
    )