import requests
import os
from dotenv import load_dotenv

load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_TOKEN")
COMPANY_ACTOR_ID = os.getenv("COMPANY_ACTOR_ID")
USER_ACTOR_ID = os.getenv("USER_ACTOR_ID")
EMPLOYEE_ACTOR_ID = os.getenv("EMPLOYEE_ACTOR_ID")


def extract_username(linkedin_url: str) -> str:
    return linkedin_url.rstrip("/").split("/")[-1]


# ---------- COMPANY INFO ----------
def scrape_company_info(company_url: str):
    url = f"https://api.apify.com/v2/acts/{COMPANY_ACTOR_ID}/run-sync-get-dataset-items"

    res = requests.post(
        url,
        params={"token": APIFY_TOKEN},
        json={"profileUrls": [company_url]},
        timeout=120
    )

    if res.status_code not in [200, 201]:
        return {"error": "Company scrape failed"}

    data = res.json()
    if not data:
        return {"error": "No company data"}

    item = data[0]
    return {
        "page_id": item.get("universalName"),
        "name": item.get("companyName"),
        "url": item.get("url"),
        "industry": item.get("industry"),
        "followers": item.get("followerCount"),
        "head_count": item.get("employeeCount"),
        "description": item.get("description"),
        "website": item.get("websiteUrl"),
        "profile_pic": item.get("logoResolutionResult"),
    }


# ---------- USER POSTS ----------
def scrape_user_profile(profile_url: str):
    username = extract_username(profile_url)

    url = f"https://api.apify.com/v2/acts/{USER_ACTOR_ID}/run-sync-get-dataset-items"

    res = requests.post(
        url,
        params={"token": APIFY_TOKEN},
        json={"usernames": [username], "resultsLimit": 5},
        timeout=120
    )

    if res.status_code not in [200, 201]:
        return {"error": "User scrape failed"}

    return res.json()


# ---------- COMPANY EMPLOYEES (LIMIT 10) ----------
def scrape_company_employees(company_url: str, limit: int = 10):
    url = f"https://api.apify.com/v2/acts/{EMPLOYEE_ACTOR_ID}/run-sync-get-dataset-items"

    res = requests.post(
        url,
        params={"token": APIFY_TOKEN},
        json={
            "companies": [company_url],
            "maxProfiles": limit
        },
        timeout=120
    )

    if res.status_code not in [200, 201]:
        return []

    return res.json()[:limit]
