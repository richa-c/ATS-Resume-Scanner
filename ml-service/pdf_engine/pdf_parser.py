# pyrefly: ignore [missing-import]
import pdfplumber
import tempfile
import os


def extract_text_from_pdf(file_storage):
    """
    Extract text from a PDF uploaded via Flask.

    Args:
        file_storage: A werkzeug.FileStorage object
                      from request.files["file"]

    Returns:
        str: Concatenated text from all PDF pages.

    Raises:
        ValueError: If the PDF is empty or unreadable.
    """

    # Save to a temp file so pdfplumber can read it
    temp_fd, temp_path = tempfile.mkstemp(
        suffix=".pdf"
    )

    try:

        file_storage.save(temp_path)

        text = ""

        with pdfplumber.open(temp_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        text = text.strip()

        if not text:
            raise ValueError(
                "Could not extract any text "
                "from the uploaded PDF."
            )

        return text

    finally:
        # Always clean up the temp file
        os.close(temp_fd)
        os.remove(temp_path)
