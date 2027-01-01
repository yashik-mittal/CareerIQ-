
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


def calculate_semantic_similarity(resume_text, job_description):

    # Check for empty text
    if not resume_text.strip() or not job_description.strip():

        return 0.0

    # Combine both documents
    documents = [
        resume_text,
        job_description
    ]

    # Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Calculate cosine similarity
    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    # Convert into percentage
    similarity_percentage = round(
        similarity * 100,
        2
    )

    return similarity_percentage
