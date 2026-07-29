"""
AHS Nexus Periscope â€” AI Visibility & Business Audit Tracker
Prototype v3.0 | Built for AHS Nexus by Manus AI
THEME-SAFE ARCHITECTURE: All styling uses Streamlit native CSS custom properties.
Text never disappears in light or dark mode.
"""

import streamlit as st
import pandas as pd
import random
import hashlib
import time
import re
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
# Theme-Safe CSS Architecture
# All colors bind to Streamlit's native CSS custom properties.
# Hardcoded dark-on-dark or light-on-light is eliminated.
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* â”€â”€ GLOBAL: bind to Streamlit theme variables â”€â”€ */
    .stApp {
        font-family: 'Inter', sans-serif;
        background-color: var(--background-color, #ffffff);
    }

    /* â”€â”€ HEADER â”€â”€ */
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
        color: var(--text-color, #1E293B);
        opacity: 0.7;
        font-size: 1rem;
        margin: 4px 0 0 0;
    }

    /* â”€â”€ INPUT SECTION CONTAINER â”€â”€ */
    .input-section {
        background-color: var(--secondary-background-color, #f8f9fa);
        border: 1px solid var(--border-color, #e0e0e0);
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 24px;
    }

    /* â”€â”€ BOUNDED CONTENT SUB-CONTAINER â”€â”€
       Used to wrap any custom HTML so text inherits
       the correct theme foreground color. */
    .bounded-sub {
        color: var(--text-color, #1E293B);
        padding: 12px;
        border-left: 4px solid #10B981;
        background-color: var(--secondary-background-color, #f8f9fa);
        border-radius: 0 8px 8px 0;
        margin: 10px 0;
    }
    .bounded-sub p,
    .bounded-sub span,
    .bounded-sub div {
        color: var(--text-color, #1E293B);
    }
    .bounded-sub strong {
        color: var(--text-color, #1E293B);
    }

    /* â”€â”€ METRIC VALUE COLORS (always visible on any bg) â”€â”€ */
    .metric-emerald { color: #10B981; }
    .metric-coral   { color: #EF4444; }
    .metric-gold    { color: #D97706; }
    .metric-blue    { color: #2563EB; }

    /* â”€â”€ SECTION HEADER (native-like, no hardcoded bg) â”€â”€ */
    .section-header {
        color: var(--text-color, #1E293B);
        font-size: 1.1rem;
        font-weight: 600;
        margin: 28px 0 14px 0;
        padding-bottom: 8px;
        border-bottom: 2px solid #10B981;
    }

    /* â”€â”€ AHS NEXUS REMEDIAL BOX â”€â”€
       Green box has its own explicit white/cream text
       because it overrides the page background. */
    .remedial-box {
        background: linear-gradient(135deg, #064E3B 0%, #065F46 50%, #047857 100%);
        border: 2px solid #10B981;
        border-radius: 16px;
        padding: 32px;
        margin: 28px 0;
        box-shadow: 0 0 40px rgba(16, 185, 129, 0.15);
    }
    .remedial-box h2 {
        color: #10B981;
        font-size: 1.6rem;
        font-weight: 700;
        margin: 0 0 18px 0;
    }
    .remedial-box h3 {
        color: #D1FAE5;
        font-size: 1.05rem;
        font-weight: 600;
        margin: 18px 0 8px 0;
    }
    .remedial-box p {
        color: #ECFDF5;
        font-size: 0.95rem;
        line-height: 1.6;
        margin: 0 0 6px 0;
    }
    .remedial-box .solution-item {
        background: rgba(6, 78, 59, 0.6);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 10px;
        padding: 14px 18px;
        margin: 10px 0;
    }
    .remedial-box .solution-item .fix-title {
        color: #10B981;
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 4px;
    }
    .remedial-box .solution-item .fix-detail {
        color: #D1FAE5;
        font-size: 0.88rem;
        line-height: 1.5;
    }

    /* â”€â”€ EMAIL FORM BOX (inside remedial green box) â”€â”€ */
    .email-form-box {
        background: rgba(6, 78, 59, 0.4);
        border: 1px solid rgba(16, 185, 129, 0.25);
        border-radius: 12px;
        padding: 24px;
        margin-top: 20px;
    }
    .email-form-box p {
        color: #D1FAE5;
        font-size: 0.95rem;
        margin-bottom: 14px;
    }

    /* â”€â”€ SUCCESS FLASH â”€â”€ */
    .success-flash {
        background: #10B981;
        color: #0B0F19;
        font-weight: 700;
        font-size: 1.1rem;
        text-align: center;
        padding: 18px;
        border-radius: 10px;
        margin-top: 16px;
    }

    /* â”€â”€ STREAMLIT BUTTON OVERRIDES â”€â”€ */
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
        background: #9CA3AF !important;
        color: #F3F4F6 !important;
    }

    /* â”€â”€ HEADER FOOTER HIDE â”€â”€ */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Comprehensive Global Country List
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
COUNTRIES = [
    # North America
    "United States", "Canada", "Mexico",
    # Europe
    "United Kingdom", "Germany", "France", "Italy", "Spain", "Netherlands",
    "Poland", "Belgium", "Sweden", "Norway", "Denmark", "Finland", "Portugal",
    "Ireland", "Switzerland", "Austria", "Czech Republic", "Greece", "Romania",
    "Ukraine",
    # Asia
    "India", "China", "Japan", "South Korea", "Singapore", "Malaysia",
    "Thailand", "Indonesia", "Philippines", "Vietnam", "Bangladesh", "Pakistan",
    "Sri Lanka", "Nepal", "Taiwan", "Hong Kong",
    # Africa
    "South Africa", "Nigeria", "Kenya", "Ghana", "Egypt", "Morocco",
    "Tanzania", "Uganda", "Ethiopia", "Rwanda", "Senegal", "Ivory Coast",
    "Cameroon", "Zambia", "Zimbabwe", "Botswana",
    # South America
    "Brazil", "Argentina", "Chile", "Colombia", "Peru", "Ecuador",
    "Venezuela", "Uruguay",
    # GCC / Middle East
    "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Bahrain",
    "Oman", "Jordan", "Lebanon", "Israel",
    # Oceania
    "Australia", "New Zealand",
]

# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Utility: Deterministic pseudo-random from domain
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def seed_from_domain(domain: str) -> int:
    return int(hashlib.sha256(domain.encode()).hexdigest()[:8], 16)


def deterministic_float(seed: int, idx: int, lo: float = 0.0, hi: float = 100.0) -> float:
    rng = random.Random(seed + idx)
    return round(rng.uniform(lo, hi), 1)


def deterministic_int(seed: int, idx: int, lo: int = 0, hi: int = 100) -> int:
    rng = random.Random(seed + idx)
    return rng.randint(lo, hi)


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Audit Engine â€” Business-Friendly Metrics
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

AI_ENGINES = [
    "ChatGPT",
    "Google AI Overviews",
    "Perplexity",
    "Gemini (Google)",
    "Microsoft Copilot",
    "Claude (Anthropic)",
]

# Business-friendly deficiency flags
DEFICIENCY_POOL = [
    "Website Loading Speed is below industry standard â€” visitors are leaving before the page loads.",
    "Google Search Visibility is weak â€” your business does not appear on page 1 for key searches.",
    "Booking Portal Setup is missing â€” customers cannot book or order directly from your website.",
    "Your business description is inconsistent across Google, LinkedIn, and your website.",
    "No customer reviews are visible on major review platforms like Google Reviews or Trustpilot.",
    "Your website content has not been updated in over 6 months â€” search engines treat it as stale.",
    "Missing a clear contact page or inquiry form â€” customers cannot easily reach your sales team.",
    "No comparison or pricing page on your website â€” buyers go to competitors for that information.",
    "Your social media accounts are inactive or do not link back to your website.",
    "No case studies, testimonials, or success stories published on your website.",
    "Your website is not mobile-friendly â€” over 60% of your visitors use phones.",
    "No FAQ or help section on your website â€” customers are calling instead of finding answers online.",
    "Your business is not listed on major directories like Google Business, Yelp, or industry-specific platforms.",
    "Competitor brands are recommended 3 times more often in AI search results for your industry.",
    "No press mentions or news coverage found in the past 6 months.",
    "Your website does not clearly explain what you do within the first 5 seconds of visiting.",
    "Missing a blog or news section â€” no way to demonstrate expertise to potential customers.",
    "No clear call-to-action on your homepage â€” visitors do not know what to do next.",
    "Your pricing or service details are not easy to find â€” customers must call or email to learn.",
    "No video content on your website â€” competitors are using video to build trust faster.",
]


def run_audit(domain: str, country: str) -> dict:
    """Execute the simulated business audit and return a structured result dict."""
    seed = seed_from_domain(domain)
    rng = random.Random(seed)

    # â”€â”€ Overview Metrics â”€â”€
    overall_sov = round(deterministic_float(seed, 0, 4, 68), 1)
    citation_rate = round(deterministic_float(seed, 1, max(1, overall_sov * 0.2), min(90, overall_sov * 0.7)), 1)
    sentiment_accuracy = round(deterministic_float(seed, 2, 45, 98), 1)
    prompt_coverage = round(deterministic_float(seed, 3, 10, 75), 1)

    # Revenue leak estimation
    arr_proxy = rng.randint(500_000, 8_000_000)
    visibility_gap = (100 - overall_sov) / 100
    monthly_leak = round(arr_proxy * visibility_gap * 0.08 / 12, 0)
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
    verdict_texts = {
        "strong": "Your brand is doing well online. However, there are still opportunities to grow your visibility and capture more customers.",
        "moderate": "Your brand has some online presence but is missing key opportunities. Competitors are gaining ground and you are losing potential customers.",
        "weak": "Your brand is largely invisible to potential customers searching online. You are at high risk of losing revenue to competitors who dominate search results.",
    }
    verdict_text = verdict_texts[verdict]

    # â”€â”€ Engine-by-Engine Matrix â”€â”€
    engine_rows = []
    for i, engine in enumerate(AI_ENGINES):
        mentions = deterministic_int(seed, 10 + i, 0, 200)
        citations = deterministic_int(seed, 20 + i, 0, mentions)
        recommendations = deterministic_int(seed, 30 + i, 0, citations)
        sentiment = round(deterministic_float(seed, 40 + i, 30, 100), 1)
        engine_rows.append({
            "AI Platform": engine,
            "Brand Mentions": mentions,
            "Content Cited": citations,
            "Recommended to Buyers": recommendations,
            "Reputation Score": sentiment,
        })

    # â”€â”€ Competitor Benchmarks â”€â”€
    all_competitors = [
        "AcmeSaaS", "VertexIO", "NimbusCloud", "DataForge", "CortexAI",
        "OptiFlow", "PulseMetrics", "StratosData", "NexaWorks", "ClearSignal",
    ]
    competitors = rng.sample(all_competitors, k=5)
    competitor_rows = []
    for j, comp in enumerate(competitors):
        comp_sov = round(deterministic_float(seed, 50 + j, 8, 82), 1)
        competitor_rows.append({
            "Competitor": comp,
            "Visibility Score (%)": comp_sov,
            "Content Cited (%)": round(deterministic_float(seed, 60 + j, 5, 60), 1),
            "Threat Level": "High" if comp_sov > overall_sov else ("Medium" if comp_sov > overall_sov * 0.7 else "Low"),
        })
    competitor_rows.sort(key=lambda x: x["Visibility Score (%)"], reverse=True)

    # â”€â”€ Timestamp â”€â”€
    audit_ts = datetime.now().strftime("%Y-%m-%d %H:%M UTC")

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
# AHS Nexus Remedial Solutions â€” Map deficiencies to fixes
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
SOLUTION_MAP = {
    "Website Loading Speed": "AHS Nexus can install our high-performance hosting solution and optimize your website to load in under 2 seconds, reducing customer drop-off by up to 40%. Implementation: 48 hours, one-time setup fee with zero monthly overhead.",
    "Google Search Visibility": "Our AEO Visibility Package ensures your business appears on page 1 for your top 20 search terms. We build optimized content pages and manage your Google Business profile. Starting at a flat monthly rate with guaranteed results.",
    "Booking Portal Setup": "AHS Nexus can install our ready-made, secure booking and ordering plugin directly into your website within 48 hours for a flat fee with zero monthly overhead. Works on mobile and desktop.",
    "business description is inconsistent": "Our Brand Consistency Audit and Fix service ensures your business name, description, contact info, and logo are identical across Google, LinkedIn, Facebook, Yelp, and 30+ other platforms. Completed in 5 business days.",
    "customer reviews are not visible": "We set up an automated review request system that sends customers a link to review your business on Google and industry platforms after every purchase or service. Includes a public testimonials widget for your website.",
    "content has not been updated": "AHS Nexus provides monthly content refreshes â€” new blog posts, updated service pages, and fresh case studies written by our team. Keeps search engines and AI platforms treating your site as current and authoritative.",
    "contact page or inquiry form": "We build and deploy a custom inquiry form with automated email routing so every customer question reaches the right person on your team instantly. Includes spam protection and CRM integration.",
    "comparison or pricing page": "Our sales team will create a professional comparison page and transparent pricing section on your website that helps buyers choose you over competitors. Delivered within 5 business days.",
    "social media accounts are inactive": "AHS Nexus Social Media Management provides 3 posts per week across your key platforms, growing your following and driving traffic back to your website. Includes monthly performance reports.",
    "case studies, testimonials": "Our content team interviews 3 of your happiest customers and produces professional case study pages with before/after results, quotes, and ROI figures. Each case study takes 10 business days.",
    "not mobile-friendly": "We completely redesign your website to be mobile-first, ensuring it looks and works perfectly on phones and tablets. Modern design, fast loading, and ready for Google's mobile-first indexing.",
    "FAQ or help section": "AHS Nexus builds a comprehensive FAQ page with the 15â€“25 questions your customers ask most. Reduces inbound calls by up to 60% and improves your search rankings.",
    "not listed on major directories": "Our Directory Listing Service submits your business to Google Business, Yelp, Bing Places, Apple Maps, and 25+ industry-specific directories. Includes verification and optimization of each listing.",
    "Competitor brands are recommended": "Our Competitive AEO Package monitors your top 5 competitors across all AI platforms and builds content strategies to ensure your brand is recommended first. Monthly reports and strategy sessions included.",
    "press mentions or news coverage": "AHS Nexus PR Service secures placements in 3â€“5 industry publications and news outlets per quarter, building your brand authority and improving search visibility.",
    "does not clearly explain what you do": "Our Homepage Rewrite Service delivers a new homepage that explains your value proposition in under 5 seconds, includes clear calls-to-action, and is optimized for both human visitors and AI search engines.",
    "blog or news section": "AHS Nexus Content Engine publishes 4 expert articles per month in your industry, establishing you as a thought leader and steadily improving your search rankings over 90 days.",
    "call-to-action on your homepage": "We audit your homepage and redesign the layout to include clear, prominent calls-to-action that guide visitors toward booking, contacting, or purchasing. Conversion rates typically increase by 25â€“50%.",
    "pricing or service details are not easy to find": "Our Website Restructure service reorganizes your site navigation so pricing and services are one click away from the homepage. Reduces customer confusion and increases inquiry rates.",
    "video content": "AHS Nexus Video Production creates 2 professional explainer videos per month for your website and social media. Videos increase time-on-site by 80% and build trust faster than text alone.",
}


def get_remedial_solutions(deficiencies: list) -> list:
    """Match deficiencies to AHS Nexus solutions."""
    solutions = []
    for deficiency in deficiencies:
        for keyword, solution in SOLUTION_MAP.items():
            if keyword.lower() in deficiency.lower():
                solutions.append({
                    "issue": deficiency,
                    "fix": solution,
                })
                break
    return solutions


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Excel Export
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def generate_excel(audit: dict) -> bytes:
    import io

    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        # Sheet 1: Overview
        overview_df = pd.DataFrame([
            {"Metric": "Website Audited", "Value": audit["domain"]},
            {"Metric": "Target Country", "Value": audit["country"]},
            {"Metric": "Audit Date", "Value": audit["audit_timestamp"]},
            {"Metric": "Online Visibility Score", "Value": f"{audit['overall_sov']}%"},
            {"Metric": "How Often Your Content Is Cited", "Value": f"{audit['citation_rate']}%"},
            {"Metric": "Overall Reputation Score", "Value": f"{audit['sentiment_accuracy']}%"},
            {"Metric": "How Often You Are Recommended to Buyers", "Value": f"{audit['prompt_coverage']}%"},
            {"Metric": "Estimated Monthly Revenue Lost", "Value": f"${audit['monthly_revenue_leak']:,.0f}"},
            {"Metric": "Estimated Annual Revenue Lost", "Value": f"${audit['annual_revenue_leak']:,.0f}"},
            {"Metric": "Overall Assessment", "Value": audit["verdict_text"]},
        ])
        overview_df.to_excel(writer, sheet_name="Overview", index=False)

        # Sheet 2: AI Platform Results
        engine_df = pd.DataFrame(audit["engine_matrix"])
        engine_df.to_excel(writer, sheet_name="AI Platform Results", index=False)

        # Sheet 3: Areas for Improvement
        def_df = pd.DataFrame([
            {"#": i + 1, "Issue Found": d} for i, d in enumerate(audit["deficiencies"])
        ])
        def_df.to_excel(writer, sheet_name="Areas for Improvement", index=False)

        # Sheet 4: Competitor Comparison
        comp_df = pd.DataFrame(audit["competitors"])
        comp_df.to_excel(writer, sheet_name="Competitor Comparison", index=False)

        # Sheet 5: AHS Nexus Recommendations
        solutions = get_remedial_solutions(audit["deficiencies"])
        pitch_rows = [{"Line": "AHS Nexus Periscope â€” Your Personalized Action Plan"}, {"Line": ""}]
        pitch_rows.append({"Line": f"Website: {audit['domain']}"})
        pitch_rows.append({"Line": f"Date: {audit['audit_timestamp']}"})
        pitch_rows.append({"Line": ""})
        pitch_rows.append({"Line": "Based on your audit results, here is what AHS Nexus recommends:"})
        pitch_rows.append({"Line": ""})
        for i, s in enumerate(solutions, 1):
            pitch_rows.append({"Line": f"{i}. ISSUE: {s['issue']}"})
            pitch_rows.append({"Line": f"   SOLUTION: {s['fix']}"})
            pitch_rows.append({"Line": ""})
        if not solutions:
            pitch_rows.append({"Line": "Your website is performing well! AHS Nexus can help you maintain this advantage with our ongoing monitoring service."})
        pitch_rows.extend([
            {"Line": ""},
            {"Line": "Why AHS Nexus?"},
            {"Line": "  - Continuous AI visibility monitoring across all major AI platforms"},
            {"Line": "  - Quick implementation â€” most fixes deployed within 48 hours"},
            {"Line": "  - Flat-fee pricing with no hidden costs or long-term contracts"},
            {"Line": "  - Dedicated account manager for every client"},
            {"Line": ""},
            {"Line": "Contact us at hello@ahnexus.com to schedule your free architecture review."},
        ])
        pitch_df = pd.DataFrame(pitch_rows)
        pitch_df.to_excel(writer, sheet_name="AHS Nexus Action Plan", index=False)

    return output.getvalue()


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# Streamlit App Layout
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

# Header
st.markdown("""
<div class="main-header">
    <h1>ðŸ”­ AHS Nexus Periscope</h1>
    <p>Find Out What Potential Customers See (or Don't See) When They Search for Your Business</p>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# â”€â”€ Input Section â”€â”€
st.markdown('<div class="input-section">', unsafe_allow_html=True)
col1, col2 = st.columns([3, 1])
with col1:
    domain_input = st.text_input(
        "Your Website Address",
        placeholder="e.g. yourbusiness.com",
        value="",
        key="domain_input",
    )
with col2:
    country_input = st.selectbox(
        "Where Your Customers Are",
        options=COUNTRIES,
        index=0,
        key="country_input",
    )
st.markdown('</div>', unsafe_allow_html=True)

# Run button
btn_col1, btn_col2 = st.columns([1, 4])
run_clicked = btn_col1.button("Run Free Audit", use_container_width=True)

if run_clicked:
    if not domain_input.strip():
        st.error("Please enter your website address to begin the audit.")
    else:
        with st.spinner("Scanning your online visibility across 6 AI search platforms..."):
            time.sleep(1.5)
            audit_result = run_audit(domain_input.strip(), country_input)

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # OVERVIEW METRIC CARDS â€” NATIVE st.metric
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">Your Visibility Scorecard</div>', unsafe_allow_html=True)

        m1, m2, m3, m4 = st.columns(4)

        sov_color = "ðŸŸ¢" if audit_result["overall_sov"] >= 50 else (
            "ðŸŸ¡" if audit_result["overall_sov"] >= 25 else "ðŸ”´"
        )

        with m1:
            st.metric(
                label="Online Visibility Score",
                value=f"{audit_result['overall_sov']}% {sov_color}",
                help="How often your business appears in AI search results compared to competitors.",
            )
        with m2:
            st.metric(
                label="How Often Cited as a Source",
                value=f"{audit_result['citation_rate']}%",
                help="Percentage of AI responses that cite your website content.",
            )
        with m3:
            st.metric(
                label="Estimated Monthly Revenue Lost",
                value=f"${audit_result['monthly_revenue_leak']:,.0f}",
                help="Estimated monthly revenue lost due to low AI search visibility.",
            )
        with m4:
            st.metric(
                label="Estimated Annual Revenue Lost",
                value=f"${audit_result['annual_revenue_leak']:,.0f}",
                help="Projected annual revenue loss if visibility issues are not addressed.",
            )

        # Verdict banner â€” bounded sub-container
        verdict_emoji = {"strong": "âœ…", "moderate": "âš ï¸", "weak": "ðŸš¨"}[audit_result["verdict"]]
        st.markdown(f"""
<div class="bounded-sub">
    <strong>{verdict_emoji} Assessment:</strong> {audit_result['verdict_text']}
</div>
        """, unsafe_allow_html=True)

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # AI PLATFORM RESULTS â€” NATIVE st.dataframe
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">How You Appear on Major AI Search Platforms</div>', unsafe_allow_html=True)
        st.caption("This table shows how often your business is mentioned, cited, or recommended when customers ask AI assistants about solutions in your industry.")

        engine_df = pd.DataFrame(audit_result["engine_matrix"])

        def threat_color_engine(val):
            if val >= 70:
                return "background-color: rgba(16, 185, 129, 0.15); color: var(--text-color, #1E293B);"
            elif val < 50:
                return "background-color: rgba(239, 68, 68, 0.15); color: var(--text-color, #1E293B);"
            else:
                return ""

        st.dataframe(
            engine_df.style.map(
                threat_color_engine,
                subset=["Reputation Score"],
            ),
            use_container_width=True,
            hide_index=True,
        )

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # AREAS FOR IMPROVEMENT â€” NATIVE st.code block
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">Areas That Need Improvement</div>', unsafe_allow_html=True)
        st.caption("These are the specific issues we found that are hurting your online visibility and costing you potential customers.")

        deficiency_text = ""
        for i, d in enumerate(audit_result["deficiencies"], 1):
            deficiency_text += f"{i}. {d}\n\n"

        st.code(deficiency_text.strip(), language="text")

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # COMPETITOR COMPARISON â€” NATIVE st.dataframe
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">Competitor Comparison</div>', unsafe_allow_html=True)
        st.caption("These are businesses similar to yours. Their scores show how they are outperforming you in AI search results.")

        comp_df = pd.DataFrame(audit_result["competitors"])

        def threat_color_comp(val):
            if val == "High":
                return "background-color: rgba(239, 68, 68, 0.25); color: var(--text-color, #1E293B); font-weight: bold;"
            elif val == "Medium":
                return "background-color: rgba(245, 158, 11, 0.2); color: var(--text-color, #1E293B);"
            else:
                return "background-color: rgba(16, 185, 129, 0.2); color: var(--text-color, #1E293B);"

        st.dataframe(
            comp_df.style.map(
                threat_color_comp,
                subset=["Threat Level"],
            ),
            use_container_width=True,
            hide_index=True,
        )

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # EXPORT BUTTON
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        st.markdown('<div class="section-header">Download Your Full Report</div>', unsafe_allow_html=True)

        excel_bytes = generate_excel(audit_result)
        filename = f"AHS_Periscope_Report_{audit_result['domain'].replace('.', '_')}_{audit_result['audit_timestamp'][:10]}.xlsx"

        st.download_button(
            label="Download Full Audit Report (Excel)",
            data=excel_bytes,
            file_name=filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

        st.caption("Your report includes: Visibility Scorecard, AI Platform Results, Areas for Improvement, Competitor Comparison, and a personalized AHS Nexus Action Plan.")

        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        # AHS NEXUS REMEDIAL SOLUTIONS
        # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
        solutions = get_remedial_solutions(audit_result["deficiencies"])

        st.markdown("")
        st.markdown("""
<div class="remedial-box">
    <h2>ðŸš€ Immediate Fixes by AHS Nexus</h2>
    <p>Based on the issues found in your audit, here is exactly what we can fix for you â€” and how fast:</p>
""", unsafe_allow_html=True)

        if solutions:
            for s in solutions:
                st.markdown(f"""
<div class="solution-item">
    <div class="fix-title">ðŸ”§ {s['issue'][:120]}{'...' if len(s['issue']) > 120 else ''}</div>
    <div class="fix-detail">{s['fix']}</div>
</div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
<div class="solution-item">
    <div class="fix-detail">Your website is performing well! AHS Nexus can help you maintain this advantage with our ongoing monitoring and growth service. Contact us below to learn more.</div>
</div>
            """, unsafe_allow_html=True)

        # â”€â”€ Interactive Email Booking Form â”€â”€
        st.markdown("""
<div class="email-form-box">
    <p>ðŸ“¬ Enter your email below and our team will reach out within 24 hours to schedule your <strong>Free Architecture Review</strong> â€” a personalized 30-minute session where we walk through your audit results and build a custom action plan.</p>
</div>
        """, unsafe_allow_html=True)

        email_col1, email_col2 = st.columns([3, 1])
        with email_col1:
            email_input = st.text_input(
                "Your Email Address",
                placeholder="you@yourbusiness.com",
                key="email_input",
                label_visibility="collapsed",
            )
        with email_col2:
            book_clicked = st.button(
                "Book Free Review",
                use_container_width=True,
                key="book_button",
            )

        if book_clicked:
            if not email_input.strip():
                st.warning("Please enter your email address to book your review.")
            elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email_input.strip()):
                st.warning("Please enter a valid email address (e.g., you@yourbusiness.com).")
            else:
                st.markdown(f"""
<div class="success-flash">
    âœ… Success! Your Free Architecture Review request has been submitted.<br>
    An AHS Nexus team member will contact you at <strong>{email_input.strip()}</strong> within 24 hours.
</div>
                """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

else:
    # â”€â”€ Default state: show empty placeholder â”€â”€
    st.markdown('<div class="section-header">Ready to Begin Your Free Audit</div>', unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(label="Online Visibility Score", value="â€”", help="Enter your website to see your score.")
    with m2:
        st.metric(label="How Often Cited", value="â€”", help="Enter your website to see citation data.")
    with m3:
        st.metric(label="Monthly Revenue Impact", value="â€”", help="Enter your website to estimate revenue impact.")
    with m4:
        st.metric(label="Annual Revenue Impact", value="â€”", help="Enter your website to estimate annual impact.")

    st.info("Enter your website address and select where your customers are located above, then click **Run Free Audit** to begin.")

    # Show what the user will get â€” bounded sub-container
    st.markdown("")
    st.markdown('<div class="section-header">What You Will Discover</div>', unsafe_allow_html=True)
    st.markdown("""
<div class="bounded-sub">
- **Your Online Visibility Score** â€” How often customers can actually find your business when they search
- **How You Compare to Competitors** â€” See which competitors are winning in AI search results
- **Specific Areas for Improvement** â€” Clear, jargon-free list of what is costing you customers
- **Estimated Revenue Impact** â€” How much money these issues may be costing you each month
- **Instant Action Plan** â€” Personalized fixes from AHS Nexus with clear timelines and pricing
</div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("")
st.markdown("---")
st.caption("AHS Nexus Periscope v3.0 â€” AI Visibility & Business Audit Tracker. Theme-safe architecture. Built by Manus AI. For demonstration purposes only.")
