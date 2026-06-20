/**
 * analyze.js — Resume Analyzer Page Logic
 *
 * Handles file upload UI, form validation,
 * API calls, and results rendering.
 */

document.addEventListener("DOMContentLoaded", () => {

    // ---- DOM References ----
    const uploadZone   = document.getElementById("upload-zone");
    const fileInput    = document.getElementById("file-input");
    const fileInfo     = document.getElementById("file-info");
    const fileName     = document.getElementById("file-name");
    const jobTextarea  = document.getElementById("job-description");
    const analyzeBtn   = document.getElementById("analyze-btn");
    const btnText      = document.getElementById("btn-text");

    const resultsEmpty   = document.getElementById("results-empty");
    const loadingOverlay = document.getElementById("loading-overlay");
    const resultsContent = document.getElementById("results-content");

    // Result elements
    const scoreValue     = document.getElementById("score-value");
    const gradeBadge     = document.getElementById("grade-badge");
    const recValue       = document.getElementById("rec-value");
    const simValue       = document.getElementById("sim-value");
    const simBar         = document.getElementById("sim-bar");
    const skillValue     = document.getElementById("skill-value");
    const skillBar       = document.getElementById("skill-bar");
    const matchedTags    = document.getElementById("matched-tags");
    const missingTags    = document.getElementById("missing-tags");

    let selectedFile = null;


    // =========================================
    //  FILE UPLOAD HANDLING
    // =========================================

    // Click to upload
    uploadZone.addEventListener("click", () => {
        fileInput.click();
    });

    // File selected via input
    fileInput.addEventListener("change", (e) => {
        handleFile(e.target.files[0]);
    });

    // Drag & drop
    uploadZone.addEventListener("dragover", (e) => {
        e.preventDefault();
        uploadZone.classList.add("drag-over");
    });

    uploadZone.addEventListener("dragleave", () => {
        uploadZone.classList.remove("drag-over");
    });

    uploadZone.addEventListener("drop", (e) => {
        e.preventDefault();
        uploadZone.classList.remove("drag-over");

        const file = e.dataTransfer.files[0];
        if (file) handleFile(file);
    });

    function handleFile(file) {

        if (!file) return;

        if (!file.name.toLowerCase().endsWith(".pdf")) {
            showError("Please upload a PDF file.");
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            showError("File size must be under 10 MB.");
            return;
        }

        selectedFile = file;
        uploadZone.classList.add("has-file");

        const sizeKB = (file.size / 1024).toFixed(1);
        fileName.textContent = `${file.name} (${sizeKB} KB)`;

        updateButtonState();
    }


    // =========================================
    //  FORM VALIDATION
    // =========================================

    jobTextarea.addEventListener("input", () => {
        updateButtonState();
    });

    function updateButtonState() {

        const hasFile = selectedFile !== null;
        const hasJob  = jobTextarea.value.trim().length > 0;

        analyzeBtn.disabled = !(hasFile && hasJob);
    }


    // =========================================
    //  ANALYZE
    // =========================================

    analyzeBtn.addEventListener("click", async () => {

        if (!selectedFile || !jobTextarea.value.trim()) {
            showError("Please upload a resume and enter a job description.");
            return;
        }

        // Show loading
        resultsEmpty.style.display   = "none";
        resultsContent.classList.remove("active");
        loadingOverlay.classList.add("active");
        analyzeBtn.disabled = true;
        btnText.textContent = "Analyzing...";

        try {

            const result = await analyzeResume(
                selectedFile,
                jobTextarea.value.trim()
            );

            renderResults(result);

        } catch (error) {

            showError(error.message);
            resultsEmpty.style.display = "flex";

        } finally {

            loadingOverlay.classList.remove("active");
            analyzeBtn.disabled = false;
            btnText.textContent = "Analyze Resume";
            updateButtonState();
        }
    });


    // =========================================
    //  RENDER RESULTS
    // =========================================

    function renderResults(data) {

        // ATS Score
        const score = parseFloat(data.atsScore || data.ats_score || 0);
        animateScore(score);

        // Grade
        const grade = data.grade || "N/A";
        gradeBadge.textContent = grade;
        gradeBadge.className = "grade-badge " + getGradeClass(grade);

        // Recommendation
        recValue.textContent = data.recommendation || "N/A";

        // Semantic Similarity
        const sim = parseFloat(data.semanticSimilarity || data.semantic_similarity || 0);
        simValue.textContent = sim.toFixed(1) + "%";
        setTimeout(() => {
            simBar.style.width = Math.min(sim, 100) + "%";
        }, 100);

        // Skill Match
        const skill = parseFloat(data.skillMatch || data.skill_match || 0);
        skillValue.textContent = skill.toFixed(1) + "%";
        setTimeout(() => {
            skillBar.style.width = Math.min(skill, 100) + "%";
        }, 200);

        // Matched Skills
        const matched = data.matchedSkills || data.matched_skills || [];
        renderSkillTags(matchedTags, matched, "skill-matched");

        // Missing Skills
        const missing = data.missingSkills || data.missing_skills || [];
        renderSkillTags(missingTags, missing, "skill-missing");

        // Show results
        resultsContent.classList.add("active");
    }

    function animateScore(targetScore) {

        let current = 0;
        const step = targetScore / 40;
        const interval = setInterval(() => {

            current += step;

            if (current >= targetScore) {
                current = targetScore;
                clearInterval(interval);
            }

            scoreValue.textContent = current.toFixed(1);

        }, 25);
    }

    function getGradeClass(grade) {

        const g = grade.toLowerCase();

        if (g.includes("excellent")) return "grade-excellent";
        if (g.includes("good"))      return "grade-good";
        if (g.includes("moderate"))  return "grade-moderate";
        return "grade-low";
    }

    function renderSkillTags(container, skills, className) {

        container.innerHTML = "";

        if (skills.length === 0) {
            container.innerHTML = '<span class="no-skills">None</span>';
            return;
        }

        skills.forEach(skill => {
            const tag = document.createElement("span");
            tag.className = "skill-tag " + className;
            tag.textContent = skill;
            container.appendChild(tag);
        });
    }


    // =========================================
    //  ERROR TOAST
    // =========================================

    function showError(message) {

        // Remove existing toast
        const existing = document.querySelector(".error-toast");
        if (existing) existing.remove();

        const toast = document.createElement("div");
        toast.className = "error-toast";
        toast.innerHTML = `
            <span>⚠️</span>
            <span>${message}</span>
            <button class="toast-close" onclick="this.parentElement.remove()">✕</button>
        `;

        document.body.appendChild(toast);

        // Trigger animation
        requestAnimationFrame(() => {
            toast.classList.add("show");
        });

        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            toast.classList.remove("show");
            setTimeout(() => toast.remove(), 400);
        }, 5000);
    }


    // ---- Initialize ----
    updateButtonState();
});
