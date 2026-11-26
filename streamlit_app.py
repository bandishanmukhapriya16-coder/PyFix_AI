
import streamlit as st
import pandas as pd
import plotly.express as px
import os
import sys
import html

# Import error analyzer
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.error_analyzer import analyze_input

# Page configuration
st.set_page_config(
    page_title="PyFix AI",
    page_icon="🐍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F7F5FF;
    color: #30204F;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #4B2C85 !important;
    font-weight: 800 !important;
}

/* General paragraph text */
.stApp p,
.stApp li {
    color: #30204F !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAE4FF !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #30204F !important;
    font-weight: 600 !important;
}

/* Main title */
.main-title {
    color: #4B2C85 !important;
    font-size: 38px;
    font-weight: 800;
}

/* Subtitle */
.subtitle {
    color: #55496D !important;
    font-size: 16px;
    font-weight: 600;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 18px;
    border-radius: 12px;
    border: 2px solid #D8C9F5;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #55496D !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #4B2C85 !important;
    font-weight: 800 !important;
}

/* Feature cards */
.feature-card {
    background-color: #FFFFFF !important;
    border: 2px solid #D8C9F5;
    border-radius: 14px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 15px;
    box-shadow: 0 3px 8px rgba(75, 44, 133, 0.08);
}

.feature-card h4 {
    color: #4B2C85 !important;
    font-size: 19px;
    font-weight: 800;
    margin-top: 0;
    margin-bottom: 12px;
}

.feature-card p {
    color: #30204F !important;
    font-size: 15px;
    font-weight: 600;
    line-height: 1.6;
    margin-bottom: 0;
}

/* Text area */
.stTextArea label {
    color: #30204F !important;
    font-weight: 700 !important;
}

.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #24183D !important;
    border: 2px solid #B9A6E8 !important;
    border-radius: 10px !important;
    font-size: 16px !important;
    font-weight: 500 !important;
    caret-color: #5B3FA3 !important;
}

.stTextArea textarea::placeholder {
    color: #777080 !important;
    opacity: 1 !important;
}

/* Buttons */
div.stButton > button {
    background-color: #7655C9 !important;
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    padding: 10px 24px;
    font-weight: 700 !important;
}

div.stButton > button p {
    color: #FFFFFF !important;
}

div.stButton > button:hover {
    background-color: #5B3FA3 !important;
}

/* Error history expanders */
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 2px solid #D8C9F5 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary {
    background-color: #FFFFFF !important;
    color: #4B2C85 !important;
    font-weight: 800 !important;
}

[data-testid="stExpander"] summary span {
    color: #4B2C85 !important;
}

[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background-color: #FFFFFF !important;
    color: #30204F !important;
}

[data-testid="stExpander"] p {
    color: #30204F !important;
}

/* Result card */
.result-card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 2px solid #D8C9F5;
    margin-top: 12px;
}

.result-card h3 {
    color: #4B2C85 !important;
}

.result-card p {
    color: #30204F !important;
    font-size: 15px;
    font-weight: 600;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border-radius: 10px;
}

[data-testid="stAlert"] p {
    color: #30204F !important;
    font-weight: 600 !important;
}

/* Code blocks */
[data-testid="stCode"] {
    background-color: #F0EBFA !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
    color: #55496D !important;
}

</style>
""", unsafe_allow_html=True)


# Load dataset
df = pd.read_csv("data/error_dataset.csv")


# Session state
if "history" not in st.session_state:
    st.session_state.history = []


# Sidebar
st.sidebar.title("🐍 PyFix AI")
st.sidebar.caption("Intelligent Python Debugging Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Code Analyzer", "Error History", "About"]
)


# ==================================
# DASHBOARD
# ==================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to PyFix AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent assistant for understanding Python errors.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Dataset Records", len(df))

    with col2:
        st.metric("Error Categories", df["error_type"].nunique())

    with col3:
        st.metric("Recent Analyses", len(st.session_state.history))

    st.write("")

    # Chart
    st.subheader("📊 Error Dataset Overview")

    error_counts = df["error_type"].value_counts().reset_index()
    error_counts.columns = ["Error Type", "Count"]

    fig = px.bar(
        error_counts,
        x="Error Type",
        y="Count",
        color="Count",
        title="Distribution of Python Error Categories",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#30204F",
            size=13
        ),
        title_font=dict(
            color="#4B2C85",
            size=20
        ),
        xaxis=dict(
            title_font=dict(color="#30204F"),
            tickfont=dict(color="#30204F", size=11),
            tickangle=-35
        ),
        yaxis=dict(
            title_font=dict(color="#30204F"),
            tickfont=dict(color="#30204F")
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    # Features
    st.subheader("✨ Features")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="feature-card">
            <h4>🔍 Code Analysis</h4>
            <p>Check Python code for syntax and indentation errors.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h4>🤖 ML Error Classification</h4>
            <p>Classify pasted Python error messages using machine learning.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature-card">
            <h4>💡 Suggested Fixes</h4>
            <p>Get explanations and suggested solutions from the dataset.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h4>📜 Error History</h4>
            <p>Review your recent analysis results during this session.</p>
        </div>
        """, unsafe_allow_html=True)


# ==================================
# CODE ANALYZER
# ==================================

elif page == "Code Analyzer":

    st.markdown(
        '<div class="main-title">🔍 Python Code Analyzer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Paste Python code or a Python error message below.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    user_input = st.text_area(
        "Enter your Python code or error message",
        height=260,
        placeholder="Example:\nprint(unknown_variable)"
    )

    if st.button("Analyze Now"):

        if user_input.strip():

            result = analyze_input(user_input)

            st.session_state.history.insert(0, {
                "input": user_input,
                "result": result
            })

            if result["status"] == "success":

                st.success(result["message"])
                st.info(result["details"])

            elif result["status"] == "error_detected":

                st.error("Python Error Detected")

                error_type = html.escape(str(result.get("error_type", "")))
                explanation = html.escape(str(result.get("explanation", "")))
                suggested_fix = html.escape(str(result.get("suggested_fix", "")))

                st.markdown(
                    f"""
                    <div class="result-card">
                        <h3>{error_type}</h3>
                        <p><b>Explanation:</b> {explanation}</p>
                        <p><b>Suggested Fix:</b> {suggested_fix}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if "line" in result:
                    st.warning(f"Error near line {result['line']}.")

            else:
                st.warning(result.get("message", "Unable to analyze input."))

        else:
            st.warning("Please enter code or an error message.")


# ==================================
# ERROR HISTORY
# ==================================

elif page == "Error History":

    st.markdown(
        '<div class="main-title">📜 Error History</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Your analysis history is stored during this Streamlit session."
    )

    st.write("")

    if st.session_state.history:

        for index, item in enumerate(st.session_state.history):

            with st.expander(f"Analysis {index + 1}"):

                st.markdown("**Input:**")
                st.code(item["input"])

                st.markdown("**Result:**")

                result = item["result"]

                if result["status"] == "error_detected":
                    st.markdown(
                        f"**Error Type:** {result.get('error_type', 'Unknown')}"
                    )
                    st.write(
                        "**Explanation:**",
                        result.get("explanation", "")
                    )
                    st.write(
                        "**Suggested Fix:**",
                        result.get("suggested_fix", "")
                    )

                elif result["status"] == "success":
                    st.success(result.get("message", "Analysis completed."))
                    st.write(result.get("details", ""))

                else:
                    st.write(result)

        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("No analysis history available yet.")


# ==================================
# ABOUT
# ==================================

elif page == "About":

    st.markdown(
        '<div class="main-title">About PyFix AI</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("""
    <div class="feature-card">
        <h4>🐍 Project Overview</h4>
        <p>PyFix AI is an intelligent Python error detection and debugging
        assistant designed to help beginners understand common Python errors.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🛠 Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - Scikit-learn
    - TF-IDF Vectorization
    - Linear Support Vector Classification
    - Pandas
    - Plotly
    - Python AST
    """)

    st.subheader("⚙️ Machine Learning Workflow")

    st.markdown("""
    1. Load the Python error dataset.
    2. Convert error messages into numerical features using TF-IDF.
    3. Train a Linear SVC classification model.
    4. Predict error categories from pasted error messages.
    5. Display explanations and suggested fixes.
    """)

    st.subheader("📌 Project Limitation")

    st.write("""
    The model is trained on a small sample dataset. Its predictions
    are experimental and may not correctly classify every error.

    The code analyzer checks syntax but does not detect all runtime errors.
    """)
