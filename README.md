# Lead Intelligence Pipeline – 3D In-Vitro & Safety Biology (Euprime)

This project discovers and ranks **high-probability leads** for **3D in-vitro models and safety biology solutions** using **real, verifiable scientific and funding signals**.  
The objective is to produce a **reproducible, BD-ready lead list**, not a scraped contact database.

---

## What This Does

- Identifies researchers working on **DILI, organoids, liver-on-chip, microphysiological systems**
- Enriches each lead with **institutional and geographic context**
- Applies a **probability-based scoring model (0–100)** to prioritize outreach
- Publishes ranked results automatically to **Google Sheets**

---

## Data Sources

All data is fetched programmatically from authoritative public APIs:

- **PubMed** – scientific intent (recent publications)
- **OpenAlex** – author affiliation and institution metadata
- **NIH RePORTER** – grant / budget signal (when applicable)

---

## Output

- **Ranked lead list** written to Google Sheets (clickable, verifiable)
- Transparent scoring logic for each lead
- *(Optional)* Streamlit UI for interactive verification and re-runs

---

## Scoring Logic (High-Level)

Leads are ranked using a weighted probability model that reflects real BD prioritization:

- Scientific recency
- Topic relevance (organoids, 3D culture, hepatotoxicity, etc.)
- Role fit (e.g., Toxicology / Safety)
- Geography and market relevance
- Budget signals (NIH grants, when available)

Scores range from **0–100** and are designed to **differentiate priority**, not imply absolute purchase intent.

---

## Google Sheets Authentication

- Uses a **Google Service Account**
- Credentials are **not committed** to the repository
- Authentication options:
  - Set `GOOGLE_APPLICATION_CREDENTIALS`
  - Or place `service_account.json` locally (git-ignored)

This enables secure, automated, and reproducible output generation.

---

## Compliance & Design Principles

- No LinkedIn scraping  
- Designed to integrate **compliantly** with Sales Navigator, Clay, or Apollo via CSV/API  
- Uses only legitimate, auditable data sources  
- Mirrors how real **BD and RevOps intelligence pipelines** are built

---

## Notes on Funding Signals

NIH grant data is included as an **optional budget signal**.  
For the current sample run, no active NIH-funded PIs were identified, which is expected given the **international composition of the dataset**.

---

## Why This Matters

Rather than generating long, low-quality lead lists, this system focuses on **decision-quality prioritization** — helping BD teams answer:

> *Who should we speak to first, and why?*

---

## Usage (Local)

```bash
pip install -r requirements.txt
python main.py


### Why this is compliant
- No LinkedIn scraping
- Designed to integrate with Sales Navigator / Clay / Apollo via CSV/API
- Mirrors real BD intelligence workflows
# Euprime
