# 📄 ATS Resume Scanner

> **AI-Powered Applicant Tracking System Simulation & Resume Analysis Platform**

The **ATS Resume Scanner** is a web application that evaluates how well a job seeker's resume matches a target job description. Unlike traditional ATS platforms that rely strictly on rigid keyword matching, this tool uses modern **Artificial Intelligence (AI)** and **Natural Language Processing (NLP)** — specifically sentence transformers — to perform semantic context understanding, skill extraction, missing skill identification, and automated scoring.

---

## 📸 What The Project Does

When a user uploads a PDF resume and pastes a job description, the platform:
1. **Parses & Extracts Text:** Extracts raw text directly from multi-page PDF resumes using `pdfplumber`.
2. **Performs Semantic Matching:** Uses the HuggingFace `all-MiniLM-L6-v2` Sentence Transformer model to convert both the resume and job description into 384-dimensional dense vector embeddings and computes their **cosine similarity**.
3. **Extracts & Compares Skills:** Scans both documents against a database of normalized skills (`skills_master.csv`) to identify matched skills, missing required skills, and calculate a skill match percentage.
4. **Calculates ATS Score & Grade:** Computes a weighted overall ATS score, assigns a qualitative grade (e.g., *Excellent Match*, *Good Match*, *Low Match*), and provides an actionable hiring recommendation.
5. **Renders Visual Analysis:** Displays interactive score counters, metric progress bars, and categorized skill tags in a UI.

---

## ✨ Features

- **Semantic Understanding (Beyond Keyword Matching):** Evaluates overall context and semantic meaning so candidates using synonyms or different phrasing are recognized accurately.
- **Automated PDF Parsing:** Fast text extraction from PDF files with automatic temp file cleanup and validation.
- **Skill Engine:** Identifies exact and partial skill matches against a master database and pinpoints missing critical skills.
- **Weighted ATS Scoring Model:** Combines semantic similarity (60%), skill match percentage (25%), base points, and missing skill penalties.
- **Decoupled Microservice Architecture:** 
  - Java Spring Boot backend gateway handling file uploads, REST API routing, and CORS configuration.
  - Python Flask service serving as the AI/ML engine.
- **Interactive UI:** Responsive user interface with drag-and-drop file uploading, file validation, progress bars, and animated score counters.
- **Privacy-First & Local:** Runs completely locally with zero external API dependencies or third-party cloud costs.

---

## 🛠️ Technologies Used

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend** | HTML5 / CSS3 / JavaScript (ES6+) | User interface, drag-and-drop file upload, DOM rendering, animated score counting |
| **Backend Gateway** | Java 17, Spring Boot 3.2.5 | Enterprise REST API gateway, multipart upload handling, CORS configuration, request routing |
| **Build Tool** | Apache Maven | Dependency management and build configuration for Java Spring Boot |
| **ML Engine Framework** | Python 3, Flask | Lightweight web service exposing the AI processing pipeline |
| **AI / NLP Model** | HuggingFace `sentence-transformers` (`all-MiniLM-L6-v2`) | Pre-trained Transformer model producing 384-dim text embeddings for semantic similarity |
| **ML Utilities** | `scikit-learn`, `NumPy`, `pandas` | Cosine similarity computations, vector math, and dataset management |
| **PDF Extraction** | `pdfplumber` | Accurate text parsing and extraction from PDF documents |
| **Offline Classifier** | `XGBoost`, TF-IDF (`scikit-learn`) | Offline machine learning model for resume domain category classification |

---

## 📁 Project Structure

```
ATS-Resume-Scanner/
│
├── frontend/                       # User Interface (Static Web App)
│   ├── index.html                  # Landing page (Overview, ATS explanation, Tech Stack)
│   ├── analyze.html                # Main application page (Upload form & Results dashboard)
│   ├── css/
│   │   └── style.css               # Styling (Modern dark theme, animations, layout)
│   └── js/
│       ├── api.js                  # Frontend API client (Communicates with Spring Boot backend)
│       └── analyze.js              # UI interaction logic, file validation, and dynamic rendering
│
├── backend/                        # Java Spring Boot API Gateway (Port 8080)
│   ├── pom.xml                     # Maven build & dependency specification (Java 17, Spring Boot 3.2.5)
│   └── src/main/
│       ├── java/com/ats/
│       │   ├── AtsApplication.java # Main Spring Boot application entry point
│       │   ├── config/
│       │   │   └── AppConfig.java  # CORS configuration & RestTemplate bean registration
│       │   ├── controller/
│       │   │   ├── ResumeController.java   # REST Endpoint: /api/resume/upload (PDF handling)
│       │   │   └── AnalysisController.java # REST Endpoint: /api/resume/analyze (Text mode)
│       │   ├── dto/
│       │   │   ├── AnalyzeRequest.java     # Request DTO
│       │   │   └── AnalyzeResponse.java    # Response DTO
│       │   └── service/
│       │       └── FlaskGatewayService.java # Forwards requests to Python Flask ML service
│       └── resources/
│           └── application.properties       # Server configuration (Port 8080, 10MB upload limits)
│
├── ml-service/                     # Python Flask AI/ML Microservice (Port 5001)
│   ├── app.py                      # Flask service entry point (/health, /analyze, /upload-pdf)
│   ├── config.py                   # Centralized configuration with portable paths
│   ├── pdf_engine/
│   │   └── pdf_parser.py           # Text extraction from PDF files using pdfplumber
│   ├── orchestrator/
│   │   └── resume_job_orchestrator.py # Central coordinator executing full ML pipeline
│   ├── skill_engine/
│   │   ├── skill_extractor.py      # Skill identification using skills_master.csv
│   │   ├── skill_matcher.py        # Resume vs. Job skill comparison & set operations
│   │   └── skill_normalizer.py     # Text normalization utility for skill matching
│   ├── matching_engine/
│   │   ├── semantic_similarity.py  # Lazy-loaded all-MiniLM-L6-v2 sentence transformer
│   │   └── similarity_calculator.py# Scikit-learn cosine similarity calculation
│   └── ats_engine/
│       ├── ats_predictor.py        # Orchestrates score calculation & threshold mapping
│       ├── ats_score_calculator.py # Weighted ATS scoring formula implementation
│       └── ats_thresholds.py       # Converts score values to grades & recommendations
│
├── data/                           # Runtime Reference Data
│   └── skills_master.csv           # Master database of normalized skills
│
├── models/                         # Trained Model Files (.pkl)
│   ├── resume_classifier.pkl       # XGBoost classifier model
│   ├── tfidf_vectorizer.pkl        # TF-IDF vectorizer artifact
│   └── label_encoder.pkl           # Label encoder artifact
│
├── PROJECT_EXPLAINED.md            # Comprehensive architecture & Viva demonstration guide
├── requirements.txt                # Python dependencies
└── README.md                       # Project overview and execution documentation
```

---

## ⚙️ How to Install

### Prerequisites

Ensure you have the following installed on your machine:
- **Java Development Kit (JDK):** Version 17 or higher
- **Apache Maven:** Version 3.8+ (or use an IDE with built-in Maven support)
- **Python:** Version 3.9, 3.10, 3.11, or 3.12
- **Git**

### Installation Steps

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/your-username/ATS-Resume-Scanner.git
   cd ATS-Resume-Scanner
   ```

2. **Set Up Python Virtual Environment:**
   ```bash
   # Create a virtual environment
   python -m venv myenv

   # Activate the virtual environment
   # On macOS/Linux:
   source myenv/bin/activate
   # On Windows (PowerShell):
   .\myenv\Scripts\Activate.ps1
   ```

3. **Install Python Dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Verify Java & Spring Boot Project:**
   ```bash
   cd backend
   mvn clean compile
   cd ..
   ```

---

## 🚀 How to Run

To run the complete application, start both backend services (Python Flask ML Service and Java Spring Boot Gateway) before launching the frontend interface.

### Step 1: Start the Python Flask ML Service (Port 5001)

Open a terminal, activate your virtual environment, and run:

```bash
# Make sure virtual environment is activated
source myenv/bin/activate  # Or .\myenv\Scripts\Activate.ps1 on Windows

# Navigate to ml-service and run app.py
python ml-service/app.py
```
*The Flask service will start at `http://localhost:5001`.*

### Step 2: Start the Java Spring Boot Backend Gateway (Port 8080)

Open a second terminal window and execute:

```bash
cd backend
mvn spring-boot:run
```
*The Spring Boot gateway will start at `http://localhost:8080`.*

### Step 3: Launch the Frontend Web Interface

You can open the web application in any modern web browser:

1. **Directly in browser:** Open `frontend/index.html` or `frontend/analyze.html`.
2. **Via Local Server (Recommended):**
   ```bash
   # Using Python built-in HTTP server
   cd frontend
   python -m http.server 3000
   ```
   Navigate to `http://localhost:3000` in your web browser.

---

## 📊 How It Works (Execution Flow)

1. **User Request:** The user selects a `.pdf` resume file and pastes a job description into the web frontend (`analyze.html`).
2. **Gateway Forwarding:** `api.js` submits a `POST` multipart request to Spring Boot (`http://localhost:8080/api/resume/upload`).
3. **ML Pipeline Execution:** Spring Boot forwards the payload to Flask (`http://localhost:5001/upload-pdf`), which:
   - Extracts resume text using `pdfplumber`.
   - Generates embeddings with `all-MiniLM-L6-v2` and computes cosine similarity.
   - Extracts and compares skills against `data/skills_master.csv`.
   - Computes overall ATS score, grade, and recommendation.
4. **Results Display:** The backend returns a JSON payload to the frontend, which dynamically renders the results dashboard.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
