import { useState } from "react";

function JobDescription({ jobDescription, setJobDescription }) {

    const handleChange = (event) => {
        setJobDescription(event.target.value);
    };


    return (
        <div className="job-description-container">

            <div className="job-description-header">

                <h2>
                    Job Description
                </h2>

                <span>
                    {jobDescription.length} characters
                </span>

            </div>


            <textarea
                value={jobDescription}
                onChange={handleChange}
                placeholder="Paste the job description here..."
            />


            <p className="job-description-hint">
                Paste the complete job description to get a more accurate analysis.
            </p>

        </div>
    );
}

export default JobDescription;