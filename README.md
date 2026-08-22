# AI Resume Analyzer

An AI-powered resume analysis web application that evaluates a resume against a given job description, identifies relevant skills and skill gaps, and provides an overall compatibility score.

## Overview

AI Resume Analyzer helps job seekers understand how well their resume matches a specific job description.

The application accepts a resume in PDF format and a job description as input. It extracts the resume content, identifies relevant skills, compares them with the requirements of the job description, and generates an analysis containing ATS score, skill matches, missing skills, and semantic similarity.

## Features

- Upload resumes in PDF format
- Extract text from resumes automatically
- Enter a target job description
- NLP-based skill extraction
- Keyword-based skill matching
- Identify matched and missing skills
- ATS-style resume scoring
- SBERT-based semantic similarity analysis
- AI-powered resume recommendations
- Interactive results dashboard
- React-based responsive interface

## Architecture

```text
                    User
                     |
                     v
             React Frontend
                     |
          Resume PDF + Job Description
                     |
                     v
              FastAPI Backend
                     |
              PDF Text Extraction
                     |
                     v
               Resume Text
                     |
          +----------+----------+
          |                     |
          v                     v
   Skill Extraction          SBERT
          |                     |
          v                     v
   Keyword Matching      Semantic Similarity
          |                     |
          +----------+----------+
                     |
                     v
                ATS Scoring
                     |
                     v
           AI Recommendations
                     |
                     v
              Results Dashboard