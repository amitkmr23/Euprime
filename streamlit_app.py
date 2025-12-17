import streamlit as st
from main import run_pipeline

st.set_page_config(
    page_title="Lead Scoring Agent – 3D In-Vitro Models",
    layout="wide"
)

st.title("🧬 Lead Scoring Agent – 3D In-Vitro Models")

st.markdown("""
Reproducible lead intelligence pipeline using **real scientific and funding data**.
Results are published directly to **Google Sheets**.
""")

with st.sidebar:
    keywords = st.text_input(
        "Scientific Keywords",
        "Drug-Induced Liver Injury AND 3D cell culture"
    )
    role = st.text_input(
        "Target Role",
        "Director of Toxicology"
    )
    max_results = st.slider("Number of Leads", 10, 50, 25)
    run = st.button("Run Agent")

if run:
    with st.spinner("Running pipeline on real data..."):
        df, sheet_url = run_pipeline(
            keywords, role, max_results
        )

    st.success("Completed")
    st.dataframe(df, use_container_width=True)
    st.markdown(f"### 📄 Output\n[Open Google Sheet]({sheet_url})")
