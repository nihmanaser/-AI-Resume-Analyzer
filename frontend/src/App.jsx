import { useState } from "react";

import Navbar from "./components/Navbar";
import ResumeUpload from "./components/ResumeUpload";
import JobDescription from "./components/JobDescription";
import Results from "./components/Results";

import { analyzeResume } from "./api/resumeApi";

import "./App.css";


function App() {

    const [file, setFile] = useState(null);

    const [jobDescription, setJobDescription] = useState("");

    const [showResults, setShowResults] = useState(false);

    const [isAnalyzing, setIsAnalyzing] = useState(false);

    const [analysisResults, setAnalysisResults] = useState(null);

    const [error, setError] = useState("");


    const handleAnalyze = async () => {

        if (!file) {
            alert("Please upload your resume first.");
            return;
        }

        if (!jobDescription.trim()) {
            alert("Please enter the job description.");
            return;
        }


        setIsAnalyzing(true);
        setShowResults(false);
        setError("");


        try {

            const results = await analyzeResume(
                file,
                jobDescription
            );


            console.log("Analysis results:", results);


            setAnalysisResults(results);

            setShowResults(true);

        } catch (error) {

            console.error(error);

            setError(
                "Something went wrong while analyzing your resume."
            );

        } finally {

            setIsAnalyzing(false);

        }
    };


    return (
        <>
            <Navbar />


            <main>

                <section className="hero">

                    <div className="hero-content">

                        <p className="hero-tag">
                            AI-POWERED RESUME ANALYZER
                        </p>


                        <h1>
                            Make your resume
                            <span> stand out.</span>
                        </h1>


                        <p className="hero-description">
                            Analyze your resume, identify skill gaps,
                            and get personalized AI-powered recommendations
                            to improve your chances of landing your dream job.
                        </p>


                        <ResumeUpload
                            file={file}
                            setFile={setFile}
                        />


                        <JobDescription
                            jobDescription={jobDescription}
                            setJobDescription={setJobDescription}
                        />


                        <button
                            className="analyze-button"
                            onClick={handleAnalyze}
                            disabled={isAnalyzing}
                        >

                            {isAnalyzing
                                ? "Analyzing..."
                                : "🔍 Analyze Resume"
                            }

                        </button>


                        {error && (

                            <div className="error-message">
                                {error}
                            </div>

                        )}


                        {isAnalyzing && (

                            <div className="loading-message">

                                <div className="spinner"></div>

                                <h3>
                                    Analyzing your resume...
                                </h3>

                                <p>
                                    Extracting information and comparing
                                    your resume with the job description.
                                </p>

                            </div>

                        )}

                    </div>

                </section>


                {showResults && analysisResults && (

                    <Results
                        data={analysisResults}
                    />

                )}

            </main>
        </>
    );
}


export default App;