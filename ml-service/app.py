from flask import Flask
from flask import request
from flask import jsonify

from orchestrator.resume_job_orchestrator import (
    analyze_resume_job
)

from pdf_engine.pdf_parser import (
    extract_text_from_pdf
)

app = Flask(__name__)


def convert_numpy(obj):
    """
    Recursively convert numpy types to native
    Python types so jsonify never chokes on
    np.float64 / np.int64 / np.ndarray.
    """

    try:
        import numpy as np

        if isinstance(obj, np.integer):
            return int(obj)

        if isinstance(obj, np.floating):
            return float(obj)

        if isinstance(obj, np.ndarray):
            return obj.tolist()

    except Exception:
        pass

    # Recurse into lists
    if isinstance(obj, list):
        return [convert_numpy(item) for item in obj]

    # Recurse into dicts
    if isinstance(obj, dict):
        return {
            key: convert_numpy(value)
            for key, value in obj.items()
        }

    return obj


def serialize_result(result):
    """
    Apply convert_numpy to the entire result
    dict so every value is JSON-safe.
    """
    return convert_numpy(result)


@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "UP"
    })


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    resume_text = data.get(
        "resume_text",
        ""
    )

    job_description = data.get(
        "job_description",
        ""
    )

    result = analyze_resume_job(
        resume_text,
        job_description
    )

    return jsonify(serialize_result(result))


@app.route("/upload-pdf", methods=["POST"])
def upload_pdf():
    """
    Accept a multipart PDF upload + job_description
    form field. Extract text from the PDF, run the
    ATS pipeline, and return a JSON result with all
    numpy types safely converted to native Python.
    """

    # ---- Validate file ----
    if "file" not in request.files:
        return jsonify({
            "error": "No file provided. "
                     "Use key 'file'."
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "error": "Empty filename."
        }), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({
            "error": "Only PDF files are accepted."
        }), 400

    # ---- Extract text from PDF ----
    try:
        resume_text = extract_text_from_pdf(file)
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 422

    # ---- Get job description ----
    job_description = request.form.get(
        "job_description",
        ""
    )

    if not job_description.strip():
        return jsonify({
            "error": "job_description is required."
        }), 400

    # ---- Run ATS pipeline ----
    result = analyze_resume_job(
        resume_text,
        job_description
    )

    # ---- Serialize (numpy-safe) and return ----
    return jsonify(serialize_result(result))


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5001,
        debug=True
    )