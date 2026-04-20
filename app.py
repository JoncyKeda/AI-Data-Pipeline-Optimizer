import streamlit as st
import pandas as pd
from utils.cleaner import clean_data
from utils.analyzer import analyze_data
from utils.insights import generate_insights

st.set_page_config(page_title="AI Data Pipeline", layout="wide")

st.title("📊 AI Data Pipeline Optimizer")

file = st.file_uploader("Upload CSV file", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.subheader("📄 Raw Data")
    st.dataframe(df)

    # Analyze
    summary = analyze_data(df)
    st.subheader("📊 Data Summary")
    st.write(summary)

    # Clean
    cleaned_df = clean_data(df)
    st.subheader("🧹 Cleaned Data")
    st.dataframe(cleaned_df)

    if st.button("🧠 Generate Insights"):
        insights = generate_insights(cleaned_df)
        st.subheader("💡 AI Insights")
        st.write(insights)
