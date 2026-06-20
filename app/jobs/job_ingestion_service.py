from app.jobs.adzuna_client import fetch_jobs
from app.jobs.job_normalizer import normalize_job
from app.rag.embedding_service import generate_embedding
from app.rag.vector_store import job_collection


def ingest_jobs( #
    keyword: str,
    location: str = "India"
):
    """
    Fetch jobs from Adzuna and store them in ChromaDB.
    """

    print("\n===== STARTING JOB INGESTION =====")

    jobs = fetch_jobs(
        keyword=keyword,
        location=location
    )

    print("Jobs fetched:", len(jobs))

    for job in jobs:

        normalized_job = normalize_job(job)

        print(
            f"\nProcessing: {normalized_job['title']}"
        )

        description = normalized_job[
            "description"
        ].strip()

        if not description:
            print(
                f"Skipping Job "
                f"{normalized_job['job_id']} "
                f"because description is empty."
            )
            continue

        print("Generating embedding...")

        embedding = generate_embedding(
            description
        )

        job_collection.upsert(  #
            ids=[
                normalized_job["job_id"]
            ],

            documents=[
                description
            ],

            embeddings=[
                embedding
            ],

            metadatas=[
                {
                    "title":
                        normalized_job["title"],

                    "company":
                        normalized_job["company"],

                    "location":
                        normalized_job["location"],

                    "redirect_url":
                        normalized_job[
                            "redirect_url"
                        ]
                }
            ]
        )

        print(
            f"Stored: "
            f"{normalized_job['job_id']}"
        )

    print("\n===== JOB INGESTION COMPLETED =====")

    print(
        "Total Jobs In Vector DB:",
        job_collection.count()
    )