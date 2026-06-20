import requests

from app.core.config import settings

def fetch_jobs(
    keyword: str,  # Job title to search
    location: str = "India", # Country/Location (default: India)
    page: int = 1 # Page number (default: 1)
):
    """
    Fetch jobs from Adzuna API.

    Parameters:
        keyword : Job title to search
        location : Country/Location
        page : Page number

    Returns:
        List of jobs returned by Adzuna
    """

    print("\n===== FETCHING JOBS FROM ADZUNA =====")

    url = ( #
        f"https://api.adzuna.com/v1/api/jobs/in/search/{page}"
        f"?app_id={settings.ADZUNA_APP_ID}"
        f"&app_key={settings.ADZUNA_API_KEY}"
        f"&results_per_page=10"
        f"&what={keyword}"
        f"&where={location}"
    )

    print("Request URL:")
    print(url)

    response = requests.get(url) #

    print("Status Code:", response.status_code)

    response.raise_for_status() #

    data = response.json()

    jobs = data.get("results", []) #

    print("Total Jobs Returned:", len(jobs))

    return jobs