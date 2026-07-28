# AHS Nexus Periscope — AI Visibility & AEO Tracker

**Prototype v1.0** | Built for AHS Nexus by Manus AI

---

## What Is This?

AHS Nexus Periscope is a single-page web application prototype that simulates an **AI Visibility Audit** for any given B2B domain. It evaluates how a brand appears across major AI search engines (ChatGPT, Google AI Overviews, Perplexity, Gemini, Copilot, Claude) and produces:

- An **AI Share of Voice** percentage
- A **Citation Rate** and **Sentiment Accuracy** score
- **Identified Deficiencies** (e.g., missing schema.org data, stale content, weak backlink profiles)
- An **Estimated Monthly Revenue Leak** dollar amount
- A **Competitor Benchmark Table** with threat levels
- An **Exportable Excel Report** containing all findings plus a generated AHS Nexus sales pitch

---

## Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### One-Command Setup

```bash
# 1. Navigate to the project directory
cd ahs_nexus_periscope

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the app
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`.

---

## How to Use

1. **Enter a Domain URL** (e.g., `acme-saas.com`)
2. **Select a Target Country** from the dropdown
3. **Click "Run AI Audit"**
4. Review the **Overview Metrics**, **Engine Matrix**, **Deficiencies**, and **Competitor Benchmarks**
5. **Click "Export Audit Report to Excel"** to download a formatted `.xlsx` file

---

## Features

| Feature | Description |
|---|---|
| **Dark-Mode UI** | Obsidian background (#0B0F19) with emerald (#10B981) and coral (#EF4444) accents |
| **Deterministic Audit** | Same domain always produces the same results (reproducible via SHA-256 seeding) |
| **6 AI Engines** | Evaluates visibility across ChatGPT, Google AI Overviews, Perplexity, Gemini, Copilot, and Claude |
| **Revenue Leak Calculator** | Estimates monthly and annual revenue loss based on visibility gap |
| **Deficiency Flags** | Identifies up to 7 specific AEO issues per domain |
| **Competitor Benchmarks** | Ranks competitors by AI Share of Voice with High/Medium/Low threat levels |
| **Excel Export** | Generates a multi-sheet `.xlsx` with Overview, Engine Matrix, Deficiencies, Competitors, and a pre-written sales pitch |

---

## Architecture

```
app.py              — Main Streamlit application (single file)
requirements.txt    — Python dependencies
README.md           — This file
```

The application is entirely self-contained in `app.py`. The audit engine uses a deterministic hash-based pseudo-random generator seeded by the input domain, ensuring reproducible results for demo and QA purposes.

---

## Customization Notes

- **Deficiency Pool:** Edit the `DEFICIENCY_POOL` list in `app.py` to add or modify audit flags.
- **Revenue Model:** Adjust the `monthly_leak` formula in the `run_audit()` function to match your actual pricing assumptions.
- **Competitor List:** Modify the `competitors` sample pool to reflect real competitors in your target verticals.
- **Excel Pitch:** The `generate_excel()` function contains the sales pitch template — customize it for your actual AHS Nexus offering.

---

## License

Proprietary — AHS Nexus Internal Use Only.
