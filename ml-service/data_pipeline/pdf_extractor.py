import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import os
import pdfplumber
import pandas as pd
from tqdm import tqdm
import config

BASE_PATH = config.ARCHIVE_DIR / "data" / "data"

records = []

if BASE_PATH.exists():
    for category in os.listdir(BASE_PATH):

        category_path = os.path.join(BASE_PATH, category)

        if not os.path.isdir(category_path):
            continue

        print(f"Processing {category}")

        for pdf_file in tqdm(os.listdir(category_path)):

            if not pdf_file.endswith(".pdf"):
                continue

            pdf_path = os.path.join(category_path, pdf_file)

            try:

                text = ""

                with pdfplumber.open(pdf_path) as pdf:

                    for page in pdf.pages:

                        page_text = page.extract_text()

                        if page_text:
                            text += page_text + "\n"

                records.append({
                    "resume_id": pdf_file.replace(".pdf", ""),
                    "category": category,
                    "resume_text": text,
                    "pdf_path": pdf_path
                })

            except Exception as e:

                print(f"Error: {pdf_file}")
                print(e)

df = pd.DataFrame(records)

df.to_csv(
    config.RESUME_TEXT_DATASET_CSV,
    index=False
)

print(f"Saved {len(df)} resumes")