import sys
from pathlib import Path

# Base directory (project root)
BASE_DIR = Path(__file__).resolve().parent.parent

# Ensure project root & ml-service are in sys.path for seamless imports
ML_SERVICE_DIR = BASE_DIR / "ml-service"
for path_str in [str(BASE_DIR), str(ML_SERVICE_DIR)]:
    if path_str not in sys.path:
        sys.path.insert(0, path_str)

# Directories
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
OUTPUT_DIR = ML_SERVICE_DIR / "output"
ARCHIVE_DIR = BASE_DIR / "archive"
ARTIFACTS_DIR = BASE_DIR / "artifacts"

# Files - Raw Data & Seed Files
JOB_TITLE_DES_CSV = BASE_DIR / "job_title_des.csv"
SKILLS_SEED_CSV = DATA_DIR / "skills_seed.csv"
SKILLS_MASTER_CSV = DATA_DIR / "skills_master.csv"
RESUME_CSV = ARCHIVE_DIR / "Resume" / "Resume.csv"

# Files - ML Pipeline Outputs
PROCESSED_JOBS_CSV = OUTPUT_DIR / "processed_jobs.csv"
JOB_PROFILES_CSV = OUTPUT_DIR / "job_profiles.csv"
JOB_PROFILES_PICKLE = OUTPUT_DIR / "job_profiles_with_embeddings.pkl"
RESUME_TEXT_DATASET_CSV = OUTPUT_DIR / "resume_text_dataset.csv"
MASTER_RESUME_DATASET_CSV = OUTPUT_DIR / "master_resume_dataset.csv"
DATASET_STATS_JSON = OUTPUT_DIR / "dataset_stats.json"

# Models
RESUME_CLASSIFIER_MODEL = MODELS_DIR / "resume_classifier.pkl"
TFIDF_VECTORIZER_MODEL = MODELS_DIR / "tfidf_vectorizer.pkl"
LABEL_ENCODER_MODEL = MODELS_DIR / "label_encoder.pkl"
