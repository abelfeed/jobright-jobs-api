from __future__ import annotations

import os
from typing import Any

from apify_client import ApifyClient

ACTOR_ID = "abelfeed/jobright-jobs-fast-api"


class JobrightClient:
    """Thin Python wrapper around the Abelfeed Jobright Jobs Fast API Actor."""

    def __init__(self, api_token: str | None = None) -> None:
        token = api_token or os.getenv("APIFY_TOKEN")
        if not token:
            raise ValueError(
                "Missing APIFY_TOKEN. Create a free Apify account ($5/mo free credits) "
                "at https://apify.com/abelfeed/jobright-jobs-fast-api"
            )
        self._client = ApifyClient(token)

    def fetch(
        self,
        job_titles: list[str] | None = None,
        country: str = "US",
        days_ago: int = 0,
        work_model: str = "",
        employment_type: str = "",
        seniority_filter: str = "",
        location_filter: str = "",
        company_filter: str = "",
        is_h1b_only: bool = False,
        with_salary_only: bool = False,
        max_results: int = 20,
    ) -> list[dict[str, Any]]:
        run_input: dict[str, Any] = {
            "jobTitles": job_titles or ["Software Engineer"],
            "country": country,
            "daysAgo": days_ago,
            "workModel": work_model,
            "employmentType": employment_type,
            "seniorityFilter": seniority_filter,
            "locationFilter": location_filter,
            "companyFilter": company_filter,
            "isH1BOnly": is_h1b_only,
            "withSalaryOnly": with_salary_only,
            "maxResults": max_results,
        }
        run = self._client.actor(ACTOR_ID).call(run_input=run_input)
        return list(self._client.dataset(run["defaultDatasetId"]).iterate_items())
