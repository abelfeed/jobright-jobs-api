# Jobright Jobs Fast API - Python Client, CLI & MCP

Lightweight Python client & CLI to extract live **Jobright.ai tech job listings & company funding intelligence** (salaries, Remote/Hybrid/Onsite work models, H1B sponsorship status, direct apply links, funding stage, total funding) with zero headless browsers or hidden compute fees.

Backed by the hosted [`abelfeed/jobright-jobs-fast-api`](https://apify.com/abelfeed/jobright-jobs-fast-api) Apify Actor (**$1.10-$1.80 / 1,000 jobs all-inclusive**, ~2s per 20 jobs, $5/mo free Apify credits to test).

## Quickstart (Python & CLI)

```bash
pip install abelfeed-jobright
export APIFY_TOKEN="your_apify_token"   # Free account: https://apify.com/abelfeed/jobright-jobs-fast-api
jobright-fetch --titles "Software Engineer,Backend Engineer" --country US --work-model Remote --days-ago 7 --max-results 50
```

```python
from abelfeed_jobright import JobrightClient

jr = JobrightClient()
jobs = jr.fetch(
    job_titles=["Software Engineer"],
    country="US",
    work_model="Remote",
    days_ago=7,
    with_salary_only=True,
    max_results=50,
)
print(jobs[0]["jobTitle"], jobs[0]["company"]["name"], jobs[0]["salaryDesc"])
```

## Use directly in Claude Desktop, Claude Code, Cursor or VS Code (MCP)

Connect Apify's official hosted MCP server with this Actor preloaded:

```json
{
  "mcpServers": {
    "abelfeed-jobright": {
      "url": "https://mcp.apify.com/?tools=abelfeed/jobright-jobs-fast-api"
    }
  }
}
```
