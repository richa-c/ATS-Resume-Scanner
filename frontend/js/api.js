/**
 * api.js — API Integration Layer
 *
 * Centralizes all communication with the
 * Spring Boot backend (port 8080).
 */

const API_BASE = "http://localhost:8080/api";


/**
 * Upload a PDF resume + job description and
 * get back the ATS analysis result.
 *
 * @param {File}   pdfFile        - The PDF file object
 * @param {string} jobDescription - The job description text
 * @returns {Promise<Object>}     - The ATS result JSON
 */
async function analyzeResume(pdfFile, jobDescription) {

    const formData = new FormData();

    formData.append("file", pdfFile);
    formData.append("jobDescription", jobDescription);

    const response = await fetch(
        `${API_BASE}/resume/upload`,
        {
            method: "POST",
            body: formData
            // No Content-Type header — browser sets
            // multipart/form-data + boundary automatically
        }
    );

    if (!response.ok) {

        let errorMsg = "Analysis failed.";

        try {
            const errorData = await response.json();
            errorMsg = errorData.error || errorMsg;
        } catch (_) {
            errorMsg = `Server error (${response.status})`;
        }

        throw new Error(errorMsg);
    }

    return response.json();
}


/**
 * Check if the backend is reachable.
 *
 * @returns {Promise<boolean>}
 */
async function checkHealth() {

    try {

        const response = await fetch(
            `${API_BASE.replace('/api', '')}/actuator/health`,
            { method: "GET" }
        );

        return response.ok;

    } catch (_) {
        return false;
    }
}
