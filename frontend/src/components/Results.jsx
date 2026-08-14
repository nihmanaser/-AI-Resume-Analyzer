import { useState } from "react";

function Results({ data }) {

    const {
        ats_score,
        skill_match,
        matched_skills,
        missing_skills
    } = data;


    return (
        <section className="results-section">


            <div className="results-header">

                <p className="hero-tag">
                    ANALYSIS COMPLETE
                </p>

                <h2>
                    Your Resume Analysis
                </h2>

                <p>
                    Here's how your resume performs against the job description.
                </p>

            </div>


            {/* Score Cards */}

            <div className="score-cards">


                <div className="score-card">

                    <p>
                        ATS Score
                    </p>

                    <h3>
                        {ats_score}
                        <span>/100</span>
                    </h3>

                    <small>
                        Overall resume score
                    </small>

                </div>


                <div className="score-card">

                    <p>
                        Skills Match
                    </p>

                    <h3>
                        {skill_match}
                        <span>%</span>
                    </h3>

                    <small>
                        Job skills matched
                    </small>

                </div>


                <div className="score-card">

                    <p>
                        Skills Found
                    </p>

                    <h3>
                        {matched_skills.length}
                    </h3>

                    <small>
                        Matching skills
                    </small>

                </div>

            </div>


            {/* Skills */}

            <div className="results-grid">


                <div className="result-card">

                    <h3>
                        ✅ Matching Skills
                    </h3>


                    <div className="skills-list">

                        {matched_skills.length > 0 ? (

                            matched_skills.map(
                                (skill, index) => (

                                    <span key={index}>
                                        {skill}
                                    </span>

                                )
                            )

                        ) : (

                            <p>
                                No matching skills found.
                            </p>

                        )}

                    </div>

                </div>


                <div className="result-card">

                    <h3>
                        ⚠️ Missing Skills
                    </h3>


                    <div className="skills-list missing">

                        {missing_skills.length > 0 ? (

                            missing_skills.map(
                                (skill, index) => (

                                    <span key={index}>
                                        {skill}
                                    </span>

                                )
                            )

                        ) : (

                            <p>
                                No major missing skills detected.
                            </p>

                        )}

                    </div>

                </div>

            </div>


            {/* Temporary AI section */}

            <div className="recommendations">

                <h3>
                    🤖 AI Recommendations
                </h3>

                <div className="recommendation">

                    <strong>
                        Skill gap detected
                    </strong>

                    <p>
                        Review the missing skills above and highlight
                        relevant experience if you have it.
                    </p>

                </div>


                <div className="recommendation">

                    <strong>
                        Improve your resume with measurable achievements
                    </strong>

                    <p>
                        Where possible, describe your project and internship
                        results using numbers and measurable outcomes.
                    </p>

                </div>

            </div>


        </section>
    );
}


export default Results;