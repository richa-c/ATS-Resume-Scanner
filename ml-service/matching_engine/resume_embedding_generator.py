from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def generate_resume_embedding(
    resume_text
):

    embedding = model.encode(
        resume_text
    )

    return embedding