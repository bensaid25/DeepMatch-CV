import streamlit as st
from utils import (
    extract_text_from_pdf, 
    get_dynamic_keywords, 
    generate_ai_feedback, 
    save_report_to_local
)

# App Configuration
st.set_page_config(page_title="AI Career Coach", page_icon="🤖")
st.title("🤖 AI Career Coach & Matcher")
st.markdown("---")

# User Inputs
jd_text = st.text_area("Step 1: Paste the Job Description here", height=150)
cv_file = st.file_uploader("Step 2: Upload your Resume (PDF)", type="pdf")

if st.button("Analyze & Coach Me"):
    if jd_text and cv_file:
        with st.spinner('Analyzing your profile...'):
            # 1. Analyze Data
            raw_cv = extract_text_from_pdf(cv_file)
            jd_keys = get_dynamic_keywords(jd_text)
            cv_keys = get_dynamic_keywords(raw_cv)
            
            # 2. Calculate Metrics
            matched = jd_keys.intersection(cv_keys)
            missing = jd_keys - cv_keys
            score = round((len(matched) / len(jd_keys)) * 100, 2) if jd_keys else 0
            
            # 3. Generate Coaching Phrases
            coaching_tips = generate_ai_feedback(score, matched, missing)
            
            # 4. Auto-Save Report
            report_path = save_report_to_local(score, matched, missing, coaching_tips)

            # 5. UI Presentation
            st.subheader("Result Overview")
            if score >= 80:
                st.success(f"Excellent Alignment: {score}%")
                st.balloons()
            elif score >= 50:
                st.info(f"Good Alignment: {score}%")
            else:
                st.error(f"Low Alignment: {score}%")
            
            st.caption(f"📁 History: Report saved to {report_path}")

            st.markdown("---")
            st.subheader("💡 AI Coaching Feedback")
            for tip in coaching_tips:
                st.info(tip)

            st.markdown("---")
            col1, col2 = st.columns(2)
            with col1:
                st.write("### ✅ Matched")
                st.write(", ".join(matched) if matched else "None")
            with col2:
                st.write("### 🚩 Missing")
                st.write(", ".join(missing) if missing else "Perfect!")
    else:
        st.error("Please upload both a Job Description and a CV.")