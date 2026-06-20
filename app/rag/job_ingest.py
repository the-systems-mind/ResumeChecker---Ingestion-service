from app.jobs.job_ingestion_service import ingest_jobs

job_keywords = [
    "Java Developer",
    "Python Developer",
    "WEB/UI DESIGNER"
]

for keyword in job_keywords:
    print(f"\nLoading jobs for: {keyword}")

    ingest_jobs(
        keyword=keyword
    )

print("\nAll jobs loaded successfully")