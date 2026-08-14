import { useState } from "react";

function ResumeUpload({ file, setFile }) {

    const handleFileChange = (event) => {
        const selectedFile = event.target.files[0];

        if (!selectedFile) {
            return;
        }

        // Only allow PDF
        if (selectedFile.type !== "application/pdf") {
            alert("Please upload a PDF file.");
            return;
        }

        // Maximum file size: 5MB
        if (selectedFile.size > 5 * 1024 * 1024) {
            alert("File size must be less than 5MB.");
            return;
        }

        setFile(selectedFile);
    };


    const removeFile = () => {
        setFile(null);
    };


    return (
        <div className="upload-container">

            {!file ? (
                <>
                    <div className="upload-icon">
                        📄
                    </div>

                    <h2>Upload your resume</h2>

                    <p>
                        Drag and drop your resume here, or click to browse
                    </p>

                    <label className="upload-button">
                        Choose PDF

                        <input
                            type="file"
                            accept=".pdf"
                            onChange={handleFileChange}
                            hidden
                        />
                    </label>

                    <small>
                        PDF files only • Maximum size: 5MB
                    </small>
                </>
            ) : (
                <div className="file-selected">

                    <div className="file-icon">
                        📄
                    </div>

                    <div className="file-info">

                        <h3>
                            {file.name}
                        </h3>

                        <p>
                            {(file.size / 1024 / 1024).toFixed(2)} MB
                        </p>

                    </div>

                    <button
                        className="remove-button"
                        onClick={removeFile}
                    >
                        ✕
                    </button>

                </div>
            )}

        </div>
    );
}

export default ResumeUpload;