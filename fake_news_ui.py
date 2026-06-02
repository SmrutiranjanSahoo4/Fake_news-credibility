# Complete Streamlit UI for AI Fake News Credibility Analyzer


import streamlit as st
import tempfile
import fitz
import json

from fake_news import (
    preprocess_text,
    analyze_patterns,
    analyze_evidence,
    detect_fake_news,
    extract_claims,
    analyze_claim,
    parse_claim_analysis,
    aggregate_results
)

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Fake News Credibility Analyzer",
    page_icon="📰",
    layout="wide"
)
if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main {
        padding-top: 1rem;
    }

    .title {
        font-size: 42px;
        font-weight: bold;
        color: #1E88E5;
    }

    .subtitle {
        font-size: 18px;
        color: #B0BEC5;
        margin-bottom: 20px;
    }

    .section-header {
        font-size: 24px;
        font-weight: bold;
        margin-top: 20px;
        margin-bottom: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="title">📰 AI Fake News Credibility Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Explainable AI system for credibility reasoning, claim analysis, and evidence evaluation</div>',
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.header("⚙️ System Information")

    st.markdown(
        """
### Architecture
- Preprocessing
- Pattern Analysis
- Claim Extraction
- Claim Reasoning
- Evidence Analysis
- Aggregation Engine

### AI Model
- Mistral Small

### Features
- Explainable AI
- Claim-level reasoning
- Evidence scoring
- Credibility estimation
        """
    )

    st.divider()

    if st.button("🗑️ Clear Results"):

        # Clear text area
        st.session_state["news_input"] = ""

        # Recreate file uploader
        st.session_state.reset_counter += 1

        # Remove analysis results
        keys_to_remove = [
            key for key in st.session_state.keys()
            if key not in ["news_input", "reset_counter"]
        ]

        for key in keys_to_remove:
            del st.session_state[key]

        st.rerun()

# =========================================================
# FILE READING
# =========================================================


def extract_text_from_pdf(uploaded_file):

    text = ""

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:

        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    pdf_document = fitz.open(tmp_path)

    for page in pdf_document:
        text += page.get_text()

    return text


# =========================================================
# INPUT SECTION
# =========================================================

col1, col2 = st.columns([1.2, 1])

with col1:

    st.markdown("## 📥 Input News Article")

    news_input = st.text_area(
        "Paste headline or full article",
        height=300,
        placeholder="Paste article or headline here...",
        key="news_input"
    )

    uploaded_file = st.file_uploader(
        "Upload TXT or PDF",
        type=["txt", "pdf"],
        key=f"uploaded_file_{st.session_state.reset_counter}"
    )

    analyze_button = st.button(
        "🔍 Analyze Credibility",
        use_container_width=True
    )

# =========================================================
# PROCESS INPUT
# =========================================================

if analyze_button:

    text = ""

    # =====================================================
    # FILE INPUT
    # =====================================================

    if uploaded_file is not None:

        file_type = uploaded_file.name.split(".")[-1]

        if file_type == "txt":
            text = uploaded_file.read().decode("utf-8")

        elif file_type == "pdf":
            text = extract_text_from_pdf(uploaded_file)

    # =====================================================
    # TEXT AREA INPUT
    # =====================================================

    elif news_input.strip():

        text = news_input

    # =====================================================
    # VALIDATION
    # =====================================================

    if not text.strip():

        st.warning("Please provide article text or upload a file.")
        st.stop()

    # =====================================================
    # MAIN PIPELINE
    # =====================================================

    with st.spinner("Analyzing credibility..."):

        cleaned_text = preprocess_text(text)

        # Pattern Analysis
        pattern_analysis = analyze_patterns(cleaned_text)

        # Evidence Analysis
        evidence_analysis = analyze_evidence(cleaned_text)

        # LLM Analysis
        llm_analysis = detect_fake_news(
            cleaned_text,
            pattern_analysis
        )

        # Claim Extraction
        claims = extract_claims(cleaned_text)

        # Claim Analysis
        claim_results = [
            parse_claim_analysis(
                analyze_claim(claim)
            )
            for claim in claims
        ]

        # Final Aggregation
        result = aggregate_results(
            pattern_analysis,
            evidence_analysis,
            claim_results,
            llm_analysis
        )

    # =====================================================
    # RESULT SECTION
    # =====================================================

    with col2:

        st.markdown("## 📊 Final Assessment")

        verdict = result["verdict"]
        score = result["final_score"]
        risk = result["risk_score"]

        # Verdict Color
        if "MISINFORMATION" in verdict:
            st.error(f"### {verdict}")

        elif "SUSPICIOUS" in verdict:
            st.warning(f"### {verdict}")

        elif "UNCERTAIN" in verdict:
            st.info(f"### {verdict}")

        else:
            st.success(f"### {verdict}")

        metric1, metric2 = st.columns(2)

        with metric1:
            st.metric(
                "Credibility Score",
                f"{score}/100"
            )

        with metric2:
            st.metric(
                "Risk Score",
                f"{risk}/100"
            )

        st.metric(
            "LLM Confidence",
            f"{llm_analysis['confidence']}%"
        )

        st.divider()

        st.markdown("### ⚠️ Issues Detected")

        if result["issues_detected"]:

            for issue in result["issues_detected"]:
                st.warning(issue)

        else:
            st.success("No major issues detected")

    # =====================================================
    # TABS
    # =====================================================

    tab1, tab2, tab3, tab4= st.tabs([
        "🧠 Summary",
        "📌 Claims",
        "📚 Evidence",
        "🚨 Pattern Analysis",
        # "📄 Raw JSON"
    ])

    # =====================================================
    # SUMMARY TAB
    # =====================================================

    with tab1:

        st.markdown("## 🧠 AI Analysis")

        st.write(llm_analysis["reason"])

        st.divider()

        st.markdown("## 📰 Article Preview")

        st.write(cleaned_text[:2000])

    # =====================================================
    # CLAIM ANALYSIS TAB
    # =====================================================

    with tab2:

        st.markdown("## 📌 Claim-Level Analysis")

        if claims:

            for idx, claim_data in enumerate(
                zip(claims, claim_results),
                start=1
            ):

                claim_text, analysis = claim_data

                with st.expander(f"Claim {idx}"):

                    st.markdown(f"### Claim")
                    st.write(claim_text)

                    col_a, col_b = st.columns(2)

                    with col_a:
                        st.metric(
                            "Credibility",
                            analysis["credibility"]
                        )

                    with col_b:
                        st.metric(
                            "Risk Level",
                            analysis["risk_level"]
                        )

                    st.markdown("### Reason")
                    st.write(analysis["reason"])

        else:
            st.info("No factual claims extracted")

    # =====================================================
    # EVIDENCE ANALYSIS TAB
    # =====================================================

    with tab3:

        evidence = result["evidence_analysis"]

        st.markdown("## 📚 Evidence Analysis")

        st.metric(
            "Evidence Score",
            evidence["evidence_score"]
        )

        st.divider()

        col_a, col_b = st.columns(2)

        with col_a:

            st.markdown("### Trusted Institutions")

            if evidence["trusted_entities"]:

                for item in evidence["trusted_entities"]:
                    st.success(item)

            else:
                st.info("No trusted institutions detected")

        with col_b:

            st.markdown("### Vague References")

            if evidence["vague_references"]:

                for item in evidence["vague_references"]:
                    st.warning(item)

            else:
                st.success("No vague references detected")

        st.divider()

        st.markdown("### Research Mentions")

        if evidence["research_mentions"]:

            for item in evidence["research_mentions"]:
                st.success(item)

        else:
            st.info("No research mentions detected")

        st.markdown("### Statistical Evidence")

        if evidence["statistical_sentences"]:

            st.success(
                f"{len(evidence['statistical_sentences'])} statistical references detected."
            )

            for sentence in evidence["statistical_sentences"]:

                st.info(sentence)

        else:
            st.info("No statistical evidence detected")

    # =====================================================
    # PATTERN ANALYSIS TAB
    # =====================================================

    with tab4:

        pattern = result["pattern_analysis"]

        st.markdown("## 🚨 Pattern Analysis")

        st.metric(
            "Suspicion Score",
            pattern["suspicion_score"]
        )

        st.divider()

        col_a, col_b = st.columns(2)

        with col_a:

            st.markdown("### Clickbait Words")

            if pattern["clickbait_words"]:

                for item in pattern["clickbait_words"]:
                    st.warning(item)

            else:
                st.success("No clickbait detected")

            st.markdown("### Emotional Words")

            if pattern["emotional_words"]:

                for item in pattern["emotional_words"]:
                    st.warning(item)

            else:
                st.success("No emotional manipulation detected")

            st.markdown("### Fear Phrases")

            if pattern["fear_phrases"]:

                for item in pattern["fear_phrases"]:
                    st.warning(item)

            else:
                st.success("No fear phrases detected")

        with col_b:

            st.markdown("### Conspiracy Patterns")

            if pattern["conspiracy_patterns"]:

                for item in pattern["conspiracy_patterns"]:
                    st.warning(item)

            else:
                st.success("No conspiracy patterns detected")

            st.markdown("### Absolute Claims")

            if pattern["absolute_claims"]:

                for item in pattern["absolute_claims"]:
                    st.warning(item)

            else:
                st.success("No absolute claims detected")

            st.markdown("### Capitalized Words")

            if pattern["capitalized_words"]:

                for item in pattern["capitalized_words"]:
                    st.warning(item)

            else:
                st.success("No excessive capitalization detected")

        st.divider()

        st.write(
            f"Excessive Punctuation: {pattern['excessive_punctuation']}"
        )

    # =====================================================
    # RAW JSON TAB
    # =====================================================

    # with tab5:

    #     st.markdown("## 📄 Structured Output")

    #     st.json(result)

    #     json_report = json.dumps(
    #         result,
    #         indent=2
    #     )

    #     st.download_button(
    #         label="⬇️ Download JSON Report",
    #         data=json_report,
    #         file_name="credibility_report.json",
    #         mime="application/json"
    #     )
