# Security Policy

## Reporting a Vulnerability

If you discover a security issue in `abelfeed-jobright` or this repository, please report it privately through [GitHub Security Advisories](https://github.com/abelfeed/jobright-jobs-api/security/advisories/new).

Please do not open public issues for undisclosed security vulnerabilities. We aim to acknowledge reports within 48 hours and publish a fix promptly.

## Supply-Chain & Privacy Guarantees

- **Open-source client code**: All Python SDK and CLI source code in this repository is published under the MIT License.
- **OIDC Trusted Publishing**: Official PyPI releases of `abelfeed-jobright` are built and published directly from GitHub Actions using PyPI Trusted Publishing (OIDC), with no long-lived API tokens stored in repository secrets.
- **Credentials handling**: API tokens are read only from explicit arguments or the local `APIFY_TOKEN` environment variable and are never logged or persisted by this client.
- **Public data only**: Underlying extractors target strictly public business, market, or procurement records (zero personal PII).
