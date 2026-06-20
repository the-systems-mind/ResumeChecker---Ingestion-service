from app.rag.embedding_service import generate_embedding
from app.rag.vector_store import job_collection #1

def retrieve_context(query: str):

    print("Retrieving Context...")

    query_embedding = generate_embedding(
        query
    ) #

    results = job_collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    ) #

    print("\n===== RAW METADATA =====")
    print(results.get("metadatas"))

    metadata = results.get(
        "metadatas",
        [[]]
    )[0]

    matched_jobs = []

    for item in metadata:

        if item is None:
            continue

        matched_jobs.append( #
        {
            "title": item.get("title"),
            "company": item.get("company"),
            "location": item.get("location"),
            "redirect_url": item.get("redirect_url")
        }
    )

    return {
        "matched_jobs": matched_jobs
    }