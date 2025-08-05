import streamlit as st
from code_reviewer import review_code

st.set_page_config(page_title="AI Code Reviewer", layout="centered")

st.title("AI Code Reviewer")
st.markdown("Paste your code and get improvement suggestions powered by GPT-4o")

# Text area for code input
code = st.text_area("🧾 Paste your code here:", height=250)

# Dropdown for language selection
language = st.selectbox("💻 Select programming language:", ["Python", "JavaScript", "Java", "C++", "Other"])

# Review button
if st.button("🔍 Review Code"):
    if not code.strip():
        st.warning("Please enter some code.")
    else:
        with st.spinner("Analyzing your code..."):
            review = review_code(code, language=language)
            st.success("Done!")
            st.markdown("### 📋 Suggestions:")
            st.markdown(review)