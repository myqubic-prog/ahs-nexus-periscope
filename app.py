"""
AHS Nexus Periscope â€” AI Visibility & AEO Tracker
Prototype v1.0 | Built for AHS Nexus by Manus AI
"""

import streamlit as st
import pandas as pd
import random
import hashlib
import time
from datetime import datetime

# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Page Configuration
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
st.set_page_config(
    page_title="AHS Nexus Periscope",
    page_icon="ðŸ”­",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Custom CSS â€” Obsidian + Emerald/Coral Theme
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* â”€â”€ Global Background & Font â”€â”€ */
    .stApp {
        background-color: #0B0F19;
        font-family: 'Inter', sans-serif;
    }

    /* â”€â”€ Header Title â”€â”€ */
    .main-header {
        text-align: center;
        padding: 10px 0 5px 0;
    }
    .main-header h1 {
        color: #10B981;
        font-size: 2.2rem;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin: 0;
    }
    .main-header p {
        color: #94A3B8;
        font-size: 1rem;
        margin: 4px 0 0 0;
    }

    /* â”€â”€ Input Section â”€â”€ */
    .input-section {
        background: linear-gradient(135deg, #111827 0%, #0F172A 100%);
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 24px;
    }

    /* â”€â”€ Metric Cards â”€â”€ */
    .metric-card {
        background: linear-gradient(135deg, #111827 0%, #0F172A 100%);
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        height: 100%;
    }
    .metric-card .metric-value {
        font-size: 2.4rem;
        font-weight: 700;
        margin: 8px 0;
    }
    .metric-card .metric-label {
        color: #94A3B8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-emerald { color: #10B981; }
    .metric-coral { color: #EF4444; }
    .metric-gold { color: #F59E0B; }
    .metric-blue { color: #3B82F6; }

    /* â”€â”€ Section Headers â”€â”€ */
    .section-header {
        color: #E2E8F0;
        font-size: 1.1rem;
        font-weight: 600;
        margin: 28px 0 14px 0;
        padding-bottom: 8px;
        border-bottom: 1px solid #1E293B;
    }

    /* â”€â”€ Streamlit Overrides â”€â”€ */
    div[data-testid="stButton"] button {
        background: linear-gradient(135deg, #10B981, #059669);
        color: #0B0F19;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 10px 28px;
        font-size: 1rem;
    }
    div[data-testid="stButton"] button:hover {
        background: linear-gradient(135deg, #34D399, #10B981);
        color: #0B0F19;
    }
    div[data-testid="stButton"] button:disabled {
        background: #374151 !important;
        color: #9CA3AF !important;
    }

    .stTextInput > div > div > input {
        background-color: #111827;
        border: 1px solid #374151;
        color: #E2E8F0;
        border-radius: 8px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #10B981;
    }
    .stSelectbox > div > div > div {
        background-color: #111827;
        border: 1px solid #374151;
        color: #E2E8F0;
        border-radius: 8px;
    }

    /* â”€â”€ Tables â”€â”€ */
    .stDataFrame {
        background: #111827 !important;
        border-radius: 8px;
    }

    /* â”€â”€ Sidebar hide â”€â”€ */
    header[data-testid="stHeader"] {
        background-color: #0B0F19 !important;
    }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Utility: Deterministic pseudo-random from domain
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def seed_from_domain(domain: str) -> int:
    """Generate a deterministic seed from the domain string."""
    return int(hashlib.sha256(domain.encode()).hexdigest()[:8], 16)


def deterministic_float(seed: int, idx: int, lo: float = 0.0, hi: float = 100.0) -> float:
    rng = random.Random(seed + idx)
    return round(rng.uniform(lo, hi), 1)


def deterministic_int(seed: int, idx: int, lo: int = 0, hi: int = 100) -> int:
    rng = random.Random(seed + idx)
    return rng.randint(lo, hi)


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Audit Engine â€” Simulates Realistic AEO Metrics
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

AI_ENGINES = [
    "ChatGPT (GPT-4)",
    "Google AI Overviews",
    "Perplexity",
    "Gemini (Google)",
    "Microsoft Copilot",
    "Claude (Anthropic)",
]

ENGINE_METRIC_COLS = [
    "Mentions",
    "Citations",
    "Recommendations",
    "Sentiment Score",
]

DEFICIENCY_POOL = [
    "Missing structured schema.org/Product data on key landing pages",
    "Lacks high-authority backlink references in public forums and review sites",
    "Entity descriptions conflict across LinkedIn, Crunchbase, and official site",
    "No dedicated FAQ or comparison page targeting buyer-intent queries",
    "Thin evidence pages â€” claims lack case studies, ROI figures, or named methodology",
    "AI-overview extraction blocked by aggressive paywall or login gate on content",
    "No presence on G2, Capterra, or TrustRadius review ecosystems",
    "Brand positioning inconsistent: website says 'X' while ads say 'Y'",
    "Missing canonical URLs â€” duplicate content confuses AI citation algorithms",
    "No Wikipedia or Wikidata entity entry for the company",
    "Blog content outdated (last published >12 months ago)",
    "Lacks vertical-specific content (no industry case studies or benchmarks)",
    "No press mentions from Tier-1 tech publications in the past 6 months",
    "Social proof insufficient â€” fewer than 50 verified reviews across platforms",
    "Competitor brands appear 3x more frequently in AI-generated 'best' lists",
    "No structured data markup for organization, product, or service pages",
    "Customer testimonials are not publicly crawlable (behind login)",
    "Missing comparison pages targeting 'X vs Y' buyer queries",
    "No API documentation or developer portal indexed for technical queries",
    "Lacks thought-leadership content (whitepapers, benchmarks, original research)",
]

VERDICT_POOLS = {
    "strong": [
        "Brand appears consistently across major AI engines with positive sentiment.",
        "Structured data and entity signals are well-configured.",
        "Competitive share-of-voice is above industry median.",
    ],
    "moderate": [
        "Brand is present but inconsistently represented across AI platforms.",
        "Some content pages lack the depth needed for AI citation.",
        "Competitors are gaining ground in key query categories.",
    ],
    "weak": [
        "Brand is largely invisible in AI-generated answers for core queries.",
        "Critical entity signals are missing or conflicting.",
        "Revenue leak risk is elevated â€” competitors dominate AI recommendations.",
    ],
}


def run_audit(domain: str, country: str) -> dict:
    """
    Execute the simulated AEO audit and return a structured result dict.
    All metrics are deterministically generated from the domain hash so
    the same input always yields the same output (reproducible prototype).
    """
    seed = seed_from_domain(domain)
    rng = random.Random(seed)

    # â”€â”€ Overview Metrics â”€â”€
    overall_sov = round(deterministic_float(seed, 0, 4, 68), 1)
    citation_rate = round(deterministic_float(seed, 1, max(1, overall_sov * 0.2), min(90, overall_sov * 0.7)), 1)
    sentiment_accuracy = round(deterministic_float(seed, 2, 45, 98), 1)
    prompt_coverage = round(deterministic_float(seed, 3, 10, 75), 1)

    # Revenue leak estimation
    # Simulate vertical-based annual recurring revenue (ARR) proxy
    arr_proxy = rng.randint(500_000, 8_000_000)
    visibility_gap = (100 - overall_sov) / 100
    monthly_leak = round(arr_proxy * visibility_gap * 0.08 / 12, 0)  # ~8% attribution to organic/AI
    annual_leak = round(monthly_leak * 12, 0)

    # Deficiencies â€” pick 3â€“7 based on score
    n_deficiencies = rng.randint(3, 7) if overall_sov < 40 else rng.randint(1, 4)
    sampled = rng.sample(DEFICIENCY_POOL, min(n_deficiencies, len(DEFICIENCY_POOL)))

    # Verdict
    if overall_sov >= 50:
        verdict = "strong"
    elif overall_sov >= 25:
        verdict = "moderate"
    else:
        verdict = "weak"
    verdict_text = rng.choice(VERDICT_POOLS[verdict])

    # â”€â”€ Engine-by-Engine Matrix â”€â”€
    engine_rows = []
    for i, engine in enumerate(AI_ENGINES):
        mentions = deterministic_int(seed, 10 + i, 0, 200)
        citations = deterministic_int(seed, 20 + i, 0, mentions)
        recommendations = deterministic_int(seed, 30 + i, 0, citations)
        sentiment = round(deterministic_float(seed, 40 + i, 30, 100), 1)
        engine_rows.append({
            "AI Engine": engine,
            "Mentions": mentions,
            "Citations": citations,
            "Recommendations": recommendations,
            "Sentiment Score": sentiment,
        })

    # â”€â”€ Competitor Benchmarks â”€â”€
    competitors = rng.sample(
        ["AcmeSaaS", "VertexIO", "NimbusCloud", "DataForge", "CortexAI", "OptiFlow",
         "PulseMetrics", "StratosData", "NexaWorks", "ClearSignal"],
        k=min(5, len(["AcmeSaaS", "VertexIO", "NimbusCloud", "DataForge", "CortexAI",
                       "OptiFlow", "PulseMetrics", "StratosData", "NexaWorks", "ClearSignal"]))
    )
    competitor_rows = []
    for j, comp in enumerate(competitors):
        comp_sov = round(deterministic_float(seed, 50 + j, 8, 82), 1)
        competitor_rows.append({
            "Competitor": comp,
            "AI Share of Voice (%)": comp_sov,
            "Citation Rate (%)": round(deterministic_float(seed, 60 + j, 5, 60), 1),
            "Threat Level": "High" if comp_sov > overall_sov else ("Medium" if comp_sov > overall_sov * 0.7 else "Low"),
        })
    competitor_rows.sort(key=lambda x: x["AI Share of Voice (%)"], reverse=True)

    # â”€â”€ Timestamp â”€â”€
    audit_ts = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

    return {
        "domain": domain,
        "country": country,
        "audit_timestamp": audit_ts,
        "overall_sov": overall_sov,
        "citation_rate": citation_rate,
        "sentiment_accuracy": sentiment_accuracy,
        "prompt_coverage": prompt_coverage,
        "monthly_revenue_leak": monthly_leak,
        "annual_revenue_leak": annual_leak,
        "arr_proxy": arr_proxy,
        "deficiencies": sampled,
        "verdict": verdict,
        "verdict_text": verdict_text,
        "engine_matrix": engine_rows,
        "competitors": competitor_rows,
    }


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Excel Export
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def generate_excel(audit: dict) -> bytes:
    """Generate an XLSX audit report using pandas + openpyxl."""
    import io
    from openpyxl import load_workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        # â”€â”€ Sheet 1: Overview â”€â”€
        overview_df = pd.DataFrame([
            {"Metric": "Audited Domain", "Value": audit["domain"]},
            {"Metric": "Target Country", "Value": audit["country"]},
            {"Metric": "Audit Timestamp", "Value": audit["audit_timestamp"]},
            {"Metric": "AI Share of Voice (%)", "Value": audit["overall_sov"]},
            {"Metric": "Citation Rate (%)", "Value": audit["citation_rate"]},
            {"Metric": "Sentiment Accuracy (%)", "Value": audit["sentiment_accuracy"]},
            {"Metric": "Prompt Coverage (%)", "Value": audit["prompt_coverage"]},
            {"Metric": "Estimated Monthly Revenue Leak", "Value": f"${audit['monthly_revenue_leak']:,.0f}"},
            {"Metric": "Estimated Annual Revenue Leak", "Value": f"${audit['annual_revenue_leak']:,.0f}"},
            {"Metric": "Overall Verdict", "Value": audit["verdict_text"]},
        ])
        overview_df.to_excel(writer, sheet_name="Overview", index=False)

        # â”€â”€ Sheet 2: Engine Matrix â”€â”€
        engine_df = pd.DataFrame(audit["engine_matrix"])
        engine_df.to_excel(writer, sheet_name="Engine Matrix", index=False)

        # â”€â”€ Sheet 3: Deficiencies â”€â”€
        def_df = pd.DataFrame([
            {"#": i + 1, "Deficiency": d} for i, d in enumerate(audit["deficiencies"])
        ])
        def_df.to_excel(writer, sheet_name="Deficiencies", index=False)

        # â”€â”€ Sheet 4: Competitor Benchmarks â”€â”€
        comp_df = pd.DataFrame(audit["competitors"])
        comp_df.to_excel(writer, sheet_name="Competitors", index=False)

        # â”€â”€ Sheet 5: AHS Nexus Sales Pitch â”€â”€
        pitch_lines = [
            {"Line": "AHS Nexus Periscope â€” Executive Summary"},
            {"Line": ""},
            {"Line": f"Domain Audited: {audit['domain']}"},
            {"Line": f"Audit Date: {audit['audit_timestamp']}"},
            {"Line": ""},
            {"Line": "Dear Executive Team,"},
            {"Line": ""},
            {"Line": f"Your brand's current AI Share of Voice stands at just {audit['overall_sov']}%, meaning that when B2B buyers"},
            {"Line": f"ask AI assistants like ChatGPT, Perplexity, or Gemini about solutions in your category, your company is"},
            {"Line": f"missing from the conversation {round(100 - audit['overall_sov'], 1)}% of the time."},
            {"Line": ""},
            {"Line": f"This invisibility translates to an estimated ${audit['monthly_revenue_leak']:,.0f} per month in lost revenue â€”"},
            {"Line": f"or ${audit['annual_revenue_leak']:,.0f} annually â€” as competitors dominate AI-generated recommendations."},
            {"Line": ""},
            {"Line": "Key Findings:"},
        ]
        for i, d in enumerate(audit["deficiencies"][:5], 1):
            pitch_lines.append({"Line": f"  {i}. {d}"})

        pitch_lines.extend([
            {"Line": ""},
            {"Line": "Why AHS Nexus Periscope?"},
            {"Line": "  â€¢ Continuous AI visibility monitoring across all major LLM platforms"},
            {"Line": "  â€¢ Automated deficiency detection with prioritized fix recommendations"},
            {"Line": "  â€¢ Competitor benchmarking and share-of-voice tracking"},
            {"Line": "  â€¢ Dedicated AEO strategist onboarding within 48 hours"},
            {"Line": ""},
            {"Line": "Next Steps: Schedule a 30-minute Periscope Deep Dive to review your full audit results"},
            {"Line": "and receive a customized 90-day visibility improvement roadmap."},
            {"Line": ""},
            {"Line": "â€” AHS Nexus Sales Team"},
        ])
        pitch_df = pd.DataFrame(pitch_lines)
        pitch_df.to_excel(writer, sheet_name="AHS Nexus Pitch", index=False)

    return output.getvalue()


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Streamlit App Layout
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

# Header
st.markdown("""
<div class="main-header">
    <h1>ðŸ”­ AHS Nexus Periscope</h1>
    <p>AI Visibility & Answer Engine Optimization Tracker â€” Prototype v1.0</p>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# â”€â”€ Input Section â”€â”€
st.markdown('<div class="input-section">', unsafe_allow_html=True)
col1, col2 = st.columns([3, 1])
with col1:
    domain_input = st.text_input(
        "Domain URL",
        placeholder="e.g. acme-saas.com",
        value="",
        key="domain_input",
    )
with col2:
    country_input = st.selectbox(
        "Target Country",
        options=["United States", "United Kingdom", "Canada", "Australia", "Germany",
                 "India", "Singapore", "Netherlands", "France", "Japan"],
        index=0,
        key="country_input",
    )
st.markdown('</div>', unsafe_allow_html=True)

# Run button
btn_col1, btn_col2 = st.columns([1, 4])
run_clicked = btn_col1.button("Run AI Audit", use_container_width=True)

if run_clicked:
    if not domain_input.strip():
        st.error("Please enter a domain URL to audit.")
    else:
        with st.spinner("Auditing AI visibility across 6 search engines..."):
            time.sleep(1.5)  # Simulate processing
            audit_result = run_audit(domain_input.strip(), country_input)

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # OVERVIEW METRIC CARDS
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">ðŸ“Š Audit Overview</div>', unsafe_allow_html=True)

        sov_color = "metric-emerald" if audit_result["overall_sov"] >= 50 else (
            "metric-gold" if audit_result["overall_sov"] >= 25 else "metric-coral"
        )

        m1, m2, m3, m4 = st.columns(4)

        with m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">AI Share of Voice</div>
                <div class="metric-value {sov_color}">{audit_result['overall_sov']}%</div>
            </div>
            """, unsafe_allow_html=True)

        with m2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Citation Rate</div>
                <div class="metric-value metric-blue">{audit_result['citation_rate']}%</div>
            </div>
            """, unsafe_allow_html=True)

        with m3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Est. Monthly Revenue Leak</div>
                <div class="metric-value metric-coral">${audit_result['monthly_revenue_leak']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)

        with m4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Est. Annual Revenue Leak</div>
                <div class="metric-value metric-coral">${audit_result['annual_revenue_leak']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)

        # Verdict banner
        verdict_emoji = {"strong": "âœ…", "moderate": "âš ï¸", "weak": "ðŸš¨"}[audit_result["verdict"]]
        st.info(f"{verdict_emoji} **Verdict:** {audit_result['verdict_text']}")

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # ENGINE-BY-ENGINE MATRIX
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">ðŸ¤– Engine-by-Engine Visibility Matrix</div>', unsafe_allow_html=True)

        engine_df = pd.DataFrame(audit_result["engine_matrix"])
        st.dataframe(
            engine_df.style.apply(
                lambda row: ["background-color: rgba(16, 185, 129, 0.15)" if row["Sentiment Score"] >= 70
                             else "background-color: rgba(239, 68, 68, 0.15)" if row["Sentiment Score"] < 50
                             else "" for _ in row],
                axis=1,
            ),
            use_container_width=True,
            hide_index=True,
        )

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # DEFICIENCIES
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">ðŸ” Identified Deficiencies</div>', unsafe_allow_html=True)

        for i, d in enumerate(audit_result["deficiencies"], 1):
            st.markdown(f"- **{i}.** {d}")

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # COMPETITOR BENCHMARK TABLE
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">ðŸ“ˆ Competitor Benchmark Table</div>', unsafe_allow_html=True)

        comp_df = pd.DataFrame(audit_result["competitors"])

        def threat_color(val):
            if val == "High":
                return "background-color: rgba(239, 68, 68, 0.25); color: #EF4444;"
            elif val == "Medium":
                return "background-color: rgba(245, 158, 11, 0.2); color: #F59E0B;"
            else:
                return "background-color: rgba(16, 185, 129, 0.2); color: #10B981;"

        st.dataframe(
            comp_df.style.map(
                threat_color,
                subset=["Threat Level"],
            ),
            use_container_width=True,
            hide_index=True,
        )

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # EXPORT BUTTON
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">ðŸ“¤ Export</div>', unsafe_allow_html=True)

        excel_bytes = generate_excel(audit_result)
        filename = f"AHS_Periscope_Audit_{audit_result['domain'].replace('.', '_')}_{audit_result['audit_timestamp'][:10]}.xlsx"

        st.download_button(
            label="Export Audit Report to Excel",
            data=excel_bytes,
            file_name=filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

        st.caption("Export includes: Overview metrics, Engine Matrix, Deficiencies, Competitor Benchmarks, and a generated AHS Nexus sales pitch.")

else:
    # â”€â”€ Default state: show empty placeholder â”€â”€
    st.markdown('<div class="section-header">Awaiting Audit Input</div>', unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    for col in [m1, m2, m3, m4]:
        with col:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Enter a domain above</div>
                <div class="metric-value" style="color: #374151;">â€”</div>
            </div>
            """, unsafe_allow_html=True)

    st.info("Enter a domain URL and target country above, then click **Run AI Audit** to begin.")

# Footer
st.markdown("")
st.markdown("---")
st.caption("AHS Nexus Periscope v1.0 â€” AI Visibility & AEO Tracker Prototype. Built by Manus AI. For demonstration purposes only.")
