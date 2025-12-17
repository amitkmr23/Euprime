## Lead Intelligence Agent – 3D In-Vitro Models

This project discovers and ranks high-probability leads for 3D in-vitro
and safety biology solutions using real, verifiable data sources.

### Data Sources
- PubMed (scientific intent)
- OpenAlex (author affiliation)
- NIH RePORTER (grant / budget signal)

### Output
- Ranked leads published to Google Sheets
- Optional Streamlit UI for verification

### Google Sheets Auth
Uses a Google Service Account.
Credentials are not committed.
Set `GOOGLE_APPLICATION_CREDENTIALS` or place `service_account.json`
locally.

### Why this is compliant
- No LinkedIn scraping
- Designed to integrate with Sales Navigator / Clay / Apollo via CSV/API
- Mirrors real BD intelligence workflows
# Euprime
