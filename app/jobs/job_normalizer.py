def normalize_job(job: dict) -> dict:
    """
    Convert Adzuna job JSON into our internal format.
    """

    return {
        "job_id": str(job.get("id", "")), #

        "title": job.get("title", ""), 

        "company": job.get("company", {}).get(
            "display_name",
            "Unknown Company"
        ), 

        "location": job.get("location", {}).get(
            "display_name",
            "Unknown Location"
        ),

        "description": job.get(
            "description",
            ""
        ),

        "redirect_url": job.get( # 
            "redirect_url",
            ""
        )
    }