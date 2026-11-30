# Jobright Jobs API (Python SDK, CLI & MCP)

[![CI](https://github.com/abelfeed/jobright-jobs-api/actions/workflows/ci.yml/badge.svg)](https://github.com/abelfeed/jobright-jobs-api/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/abelfeed-jobright.svg)](https://pypi.org/project/abelfeed-jobright/)
[![Python](https://img.shields.io/pypi/pyversions/abelfeed-jobright.svg)](https://pypi.org/project/abelfeed-jobright/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Glama MCP Score](https://glama.ai/mcp/servers/abelfeed/jobright-jobs-api/badges/score.svg)](https://glama.ai/mcp/servers/abelfeed/jobright-jobs-api)

Open-source Python client, CLI (`jobright-fetch`), and Model Context Protocol (MCP) manifest for querying Jobright.ai tech job listings and company funding intelligence (salaries, Remote/Hybrid/Onsite work models, H1B sponsorship status, direct apply URLs, and funding stage).

## Installation

```bash
pip install abelfeed-jobright
export APIFY_TOKEN="your_apify_token"
```

## Python Usage

```python
from abelfeed_jobright import JobrightClient

client = JobrightClient()
jobs = client.fetch(
    job_titles=["Software Engineer"],
    country="US",
    work_model="Remote",
    days_ago=7,
    with_salary_only=True,
    max_results=50,
)
print(jobs[0]["jobTitle"], jobs[0]["company"]["name"], jobs[0]["salaryDesc"])
```

## CLI Usage

```bash
jobright-fetch --titles "Software Engineer,Backend Engineer" --country US --work-model Remote --days-ago 7 --max-results 50
```

## MCP Server (Claude Desktop / Cursor / VS Code)

Registered on the Official MCP Registry as `io.github.abelfeed/jobright-jobs` (see [server.json](server.json)):

```json
{
  "mcpServers": {
    "abelfeed-jobright": {
      "url": "https://mcp.apify.com/?tools=abelfeed/jobright-jobs-fast-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## Development & Testing

```bash
pip install -e . pytest
pytest -v
```

## Hosted Backend & Security

This package is a thin MIT-licensed wrapper around the hosted Apify Actor [`abelfeed/jobright-jobs-fast-api`](https://apify.com/abelfeed/jobright-jobs-fast-api). See [SECURITY.md](SECURITY.md) for vulnerability disclosure and OIDC Trusted Publishing details.

## License

MIT - see [LICENSE](LICENSE).
