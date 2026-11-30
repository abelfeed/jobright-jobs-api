from __future__ import annotations

import argparse
import json

from .client import JobrightClient


def main() -> None:
    p = argparse.ArgumentParser(description="Fetch Jobright.ai jobs & company funding data via Abelfeed API.")
    p.add_argument("--titles", default="Software Engineer", help="Comma-separated job titles")
    p.add_argument("--country", default="US", help="ISO-2 country code (US, GB, CA, DE, AU, IN, SG)")
    p.add_argument("--days-ago", type=int, default=0, help="Posting recency in days (0 = any)")
    p.add_argument("--work-model", default="", help="Remote, Hybrid, or Onsite")
    p.add_argument("--employment-type", default="", help="Full-time, Contract, Internship, Part-time")
    p.add_argument("--seniority", default="", help="Optional seniority filter (e.g. Senior, Lead)")
    p.add_argument("--location", default="", help="Optional city/state substring filter")
    p.add_argument("--company", default="", help="Optional company name substring filter")
    p.add_argument("--h1b-only", action="store_true", help="Keep H1B sponsorship-eligible jobs only")
    p.add_argument("--with-salary-only", action="store_true", help="Keep jobs with salaryDesc only")
    p.add_argument("--max-results", type=int, default=20)
    args = p.parse_args()

    client = JobrightClient()
    rows = client.fetch(
        job_titles=[t.strip() for t in args.titles.split(",") if t.strip()],
        country=args.country,
        days_ago=args.days_ago,
        work_model=args.work_model,
        employment_type=args.employment_type,
        seniority_filter=args.seniority,
        location_filter=args.location,
        company_filter=args.company,
        is_h1b_only=args.h1b_only,
        with_salary_only=args.with_salary_only,
        max_results=args.max_results,
    )
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
