from matching_engine.resume_embedding_generator import (
    generate_resume_embedding
)

from matching_engine.similarity_calculator import (
    calculate_similarity
)

def semantic_match(
    resume_text,
    job_embedding
):

    resume_embedding = (
        generate_resume_embedding(
            resume_text
        )
    )

    score = calculate_similarity(
        resume_embedding,
        job_embedding
    )

    return score