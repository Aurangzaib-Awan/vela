# scripts/check_jsearch.py

"""
Purpose : One-off check that JSearch has enough real Pakistan jobs before we build on it.

Run : uv run --env-file .env python -m scripts.check_jsearch "AI engineer in Pakistan"

"""

import sys

from app.jobs.sources.jsearch import search

query = sys.argv[1] if len(sys.argv) > 1 else "AI engineer in Pakistan"

jobs = search(query, date_posted="month")

print(f"{len(jobs)} jobs for {query!r}\n")

for job in jobs:
    print(f"- {job['job_title']} | {job['employer_name']} | {job['job_location']}")
    print(f"  {job['job_apply_link']}\n")
