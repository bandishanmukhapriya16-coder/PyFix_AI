
import streamlit as st
import pandas as pd
import plotly.express as px
import os
import html
from datetime import datetime
from utils.error_analyzer import analyze_input

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PyFix AI",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

DATASET_PATH = os.path.join("data", "error_dataset.csv")

if os.path.exists(DATASET_PATH):
    df = pd.read_csv(DATASET_PATH)
else:
    df = pd.DataFrame(
        columns=[
            "error_message",
            "error_type",
            "explanation",
            "suggested_fix"
        ]
    )

total_records = len(df)
total_categories = (
    df["error_type"].nunique()
    if not df.empty else 0
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #F5F3FF;
    color: #29205C !important;
}

/* MAIN CONTENT */

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ALL GENERAL TEXT */

.stApp p,
.stApp li,
.stApp label,
.stApp span {
    color: #29205C;
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: #393078 !important;
    font-weight: 800 !important;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background-color: #E9E4FF;
}

section[data-testid="stSidebar"] * {
    color: #302568 !important;
    font-weight: 600;
}

/* SIDEBAR RADIO */

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: #FFFFFF;
    padding: 10px;
    border-radius: 9px;
    margin-bottom: 7px;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #D8CEFF;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0 3px 10px rgba(75, 55, 150, 0.08);
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p {
    color: #51458C !important;
    font-weight: 700 !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #4936A3 !important;
    font-weight: 800 !important;
}

/* FEATURE CARDS */

.feature-card {
    background-color: #FFFFFF;
    border: 1px solid #D8CEFF;
    border-radius: 15px;
    padding: 20px;
    min-height: 145px;
    margin-bottom: 15px;
    box-shadow: 0 3px 10px rgba(75, 55, 150, 0.08);
}

.feature-card h3 {
    color: #4936A3 !important;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 10px;
}

.feature-card p {
    color: #29205C !important;
    font-size: 15px;
    font-weight: 600;
    line-height: 1.6;
}

/* TEXT AREA */

div[data-testid="stTextArea"] textarea {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    -webkit-text-fill-color: #1F2937 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    border: 2px solid #8B7CF6 !important;
    border-radius: 12px !important;
    opacity: 1 !important;
    caret-color: #4936A3 !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #4B5563 !important;
    -webkit-text-fill-color: #4B5563 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

div[data-testid="stTextArea"] label,
div[data-testid="stTextArea"] label p {
    color: #29205C !important;
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* BUTTONS */

div.stButton > button {
    background-color: #7057D9 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 43px;
    font-size: 16px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

div.stButton > button p,
div.stButton > button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

div.stButton > button:hover {
    background-color: #5940BE !important;
    border: 1px solid #4936A3 !important;
}

/* RESULT CARDS */

.result-card {
    background-color: #FFFFFF;
    border: 2px solid #C8B9FF;
    border-radius: 14px;
    padding: 20px;
    margin-top: 12px;
    margin-bottom: 15px;
}

.result-card h3 {
    color: #4936A3 !important;
    font-weight: 800 !important;
}

.result-card p {
    color: #29205C !important;
    font-size: 16px;
    font-weight: 600;
    line-height: 1.6;
}

/* ALERTS */

div[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border: 1px solid #C8B9FF !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #29205C !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #C8B9FF !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary span,
div[data-testid="stExpander"] summary p {
    color: #29205C !important;
    font-weight: 800 !important;
}

/* CODE BLOCKS */

.stCode,
.stCode code,
pre,
code {
    color: #29205C !important;
    background-color: #F0EDFF !important;
    font-weight: 600 !important;
}

/* CAPTIONS */

.stCaption,
div[data-testid="stCaptionContainer"] p {
    color: #51458C !important;
    font-weight: 600 !important;
}

/* DIVIDER */

hr {
    border-color: #D8CEFF !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🐍 PyFix AI")
st.sidebar.caption("Python Error Detection Assistant")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Code Analyzer",
        "Error History",
        "About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Intelligent Python Debugging")


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.title("🐍 PyFix AI Dashboard")

    st.write(
        "Welcome to PyFix AI – your intelligent "
        "Python error detection and debugging assistant."
    )

    st.markdown("---")

    # METRICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Dataset Records",
            total_records
        )

    with col2:
        st.metric(
            "Error Categories",
            total_categories
        )

    with col3:
        st.metric(
            "Recent Analyses",
            len(st.session_state.history)
        )

    st.markdown("---")

    # ERROR DISTRIBUTION

    st.subheader("📊 Error Category Distribution")

    if not df.empty and "error_type" in df.columns:

        error_counts = (
            df["error_type"]
            .value_counts()
            .reset_index()
        )

        error_counts.columns = [
            "Error Type",
            "Count"
        ]

        fig = px.bar(
            error_counts,
            x="Error Type",
            y="Count",
            color="Count",
            title="Python Error Categories",
            text="Count",
            color_continuous_scale="Purples"
        )

        fig.update_layout(
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font=dict(
                color="#29205C",
                size=13
            ),
            title_font_color="#393078",
            xaxis_title="Error Type",
            yaxis_title="Number of Records"
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No dataset records available.")

    st.markdown("---")

    # FEATURES

    st.subheader("✨ Main Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>🔍 Code Analysis</h3>
            <p>
                Analyze Python code and identify basic
                syntax and indentation errors.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>🤖 ML Error Classification</h3>
            <p>
                Uses a trained machine learning model
                to classify supplied Python error messages.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>💡 Suggested Fixes</h3>
            <p>
                Displays explanations and suggested
                corrections for recognized error categories.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>📜 Analysis History</h3>
            <p>
                Review previous analyses during
                the current application session.
            </p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# CODE ANALYZER PAGE
# --------------------------------------------------

elif page == "Code Analyzer":

    st.title("🔎 Python Code Analyzer")

    st.write(
        "Enter Python code or paste a Python error message "
        "to analyze it."
    )

    st.markdown("---")

    user_code = st.text_area(
        "Enter Python Code or Error Message",
        placeholder="Example:\nprint(unknown_variable)",
        height=220,
        key="code_input"
    )

    analyze_button = st.button(
        "🔎 Analyze Code",
        use_container_width=True
    )

    if analyze_button:

        if not user_code.strip():

            st.warning(
                "Please enter Python code or an error message."
            )

        else:

            with st.spinner("Analyzing your input..."):

                try:
                    result = analyze_input(user_code)

                    st.markdown("---")
                    st.subheader("📋 Analysis Result")

                    # SUCCESS RESULT

                    if result.get("status") == "success":

                        st.success(
                            result.get(
                                "message",
                                "No syntax errors detected!"
                            )
                        )

                        details = html.escape(
                            str(result.get("details", ""))
                        )

                        st.markdown(
                            f"""
                            <div class="result-card">
                                <h3>✅ Analysis Details</h3>
                                <p>{details}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    # ERROR RESULT

                    elif result.get("status") == "error_detected":

                        error_type = html.escape(
                            str(result.get("error_type", "Unknown Error"))
                        )

                        explanation = html.escape(
                            str(result.get("explanation", ""))
                        )

                        suggested_fix = html.escape(
                            str(result.get("suggested_fix", ""))
                        )

                        st.error(
                            f"Detected Error: {error_type}"
                        )

                        st.markdown(
                            f"""
                            <div class="result-card">
                                <h3>⚠️ Error Type</h3>
                                <p>{error_type}</p>
                            </div>

                            <div class="result-card">
                                <h3>📖 Explanation</h3>
                                <p>{explanation}</p>
                            </div>

                            <div class="result-card">
                                <h3>💡 Suggested Fix</h3>
                                <p>{suggested_fix}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        if result.get("line") is not None:
                            st.info(
                                f"Error line: {result['line']}"
                            )

                    else:

                        st.warning(
                            result.get(
                                "message",
                                "Unable to analyze the input."
                            )
                        )

                    # SAVE HISTORY

                    st.session_state.history.append({
                        "time": datetime.now().strftime(
                            "%d-%m-%Y %H:%M:%S"
                        ),
                        "input": user_code,
                        "result": result
                    })

                except Exception as error:

                    st.error(
                        "An unexpected error occurred during analysis."
                    )

                    st.code(str(error))


# --------------------------------------------------
# ERROR HISTORY PAGE
# --------------------------------------------------

elif page == "Error History":

    st.title("📜 Error Analysis History")

    st.write(
        "View the analyses performed during this application session."
    )

    st.markdown("---")

    history = st.session_state.history

    if history:

        st.metric(
            "Total Analyses",
            len(history)
        )

        for index, item in enumerate(
            reversed(history),
            start=1
        ):

            with st.expander(
                f"Analysis {index} - {item['time']}"
            ):

                st.markdown("**Input:**")

                st.code(
                    item["input"],
                    language="python"
                )

                result = item["result"]

                st.markdown("**Result:**")

                st.write(
                    "Status:",
                    result.get("status", "Unknown")
                )

                if result.get("error_type"):
                    st.write(
                        "Error Type:",
                        result["error_type"]
                    )

                if result.get("message"):
                    st.write(
                        "Message:",
                        result["message"]
                    )

                if result.get("explanation"):
                    st.write(
                        "Explanation:",
                        result["explanation"]
                    )

                if result.get("suggested_fix"):
                    st.write(
                        "Suggested Fix:",
                        result["suggested_fix"]
                    )

        st.markdown("---")

        if st.button(
            "🗑️ Clear History",
            use_container_width=True
        ):

            st.session_state.history = []

            st.rerun()

    else:

        st.info(
            "No analysis history available. "
            "Analyze some Python code first."
        )


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.title("ℹ️ About PyFix AI")

    st.markdown("""
    <div class="result-card">
        <h3>🐍 Project Overview</h3>
        <p>
            PyFix AI is an intelligent Python error detection
            and debugging assistant. It helps users understand
            common Python errors through code analysis and
            machine learning-based error classification.
        </p>
    </div>

    <div class="result-card">
        <h3>⚙️ Technologies Used</h3>
        <p>
            Python<br>
            Streamlit<br>
            Pandas<br>
            Scikit-learn<br>
            TF-IDF Vectorization<br>
            Linear Support Vector Classification<br>
            Plotly<br>
            Python AST
        </p>
    </div>

    <div class="result-card">
        <h3>🚀 Working Process</h3>
        <p>
            1. User enters Python code or an error message.<br>
            2. AST checks basic syntax and indentation.<br>
            3. The trained ML model classifies supplied error messages.<br>
            4. The application displays explanations and suggested fixes.<br>
            5. Analysis results are stored in session history.
        </p>
    </div>

    <div class="result-card">
        <h3>⚠️ Project Limitations</h3>
        <p>
            This is an educational prototype. It does not execute
            submitted code or guarantee detection of every runtime
            error. ML predictions depend on the training dataset.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption(
        "PyFix AI | Intelligent Python Error Detection and Debugging Assistant"
    )
