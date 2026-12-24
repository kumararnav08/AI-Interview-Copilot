
import streamlit as st
import pandas as pd
import plotly.express as px
import uuid
from datetime import datetime, timedelta
import extra_streamlit_components as stx

from ai_engine import generate_question, evaluate_answer
from database import create_table, save_interview, get_all_interviews
from report_generator import generate_pdf


# ==========================================
# INITIALIZATION
# ==========================================

st.set_page_config(
    page_title="Interview Copilot",
    page_icon="🎯",
    layout="wide"
)

create_table()


# ==========================================
# BROWSER-SPECIFIC DEVICE IDENTIFICATION
# ==========================================

cookie_manager = stx.CookieManager(key="device_cookie_manager")

device_id = cookie_manager.get("interview_device_id")

if not device_id:

    device_id = str(uuid.uuid4())

    cookie_manager.set(
        "interview_device_id",
        device_id,
        expires_at=datetime.now() + timedelta(days=365)
    )

    st.info("Setting up your personal interview space. Please wait...")
    st.stop()


# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

div[data-testid="stMetric"] {
    background: #172033;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263449;
}

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

h1, h2, h3 {
    color: #f8fafc;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "question": "",
    "evaluation": None,
    "current_role": "",
    "answer": "",
    "saved_evaluation": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎯 Interview Copilot")
st.sidebar.caption("AI-powered interview preparation")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Practice Interview",
        "History",
        "About"
    ]
)

# Fetch only this browser's interviews
records = get_all_interviews(device_id)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("🎯 Interview Copilot")

    st.caption(
        "Your personal AI-powered interview intelligence platform."
    )

    total = len(records)

    scores = [row[4] for row in records]

    avg = sum(scores) / total if total else 0

    best_score = max(scores) if total else 0

    passed = sum(1 for score in scores if score >= 70)

    success_rate = (
        passed / total * 100 if total else 0
    )

    st.subheader("Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Interviews", total)

    c2.metric("Average Score", f"{avg:.1f}/100")

    c3.metric("Best Score", f"{best_score}/100")

    c4.metric("70+ Score Rate", f"{success_rate:.1f}%")

    st.divider()

    if records:

        df = pd.DataFrame([
            {
                "ID": row[0],
                "Role": row[1],
                "Score": row[4],
                "Date": row[13]
            }
            for row in records
        ])

        # SCORE TREND

        st.subheader("📈 Interview Performance Trend")

        trend = df.sort_values("ID")

        fig = px.line(
            trend,
            x="ID",
            y="Score",
            color="Role",
            markers=True,
            title="Your Progress Across Interviews",
            range_y=[0, 100],
            hover_data=["Date"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ROLE ANALYTICS

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Role-wise Performance")

            role_avg = (
                df.groupby("Role")["Score"]
                .mean()
                .reset_index()
            )

            fig2 = px.bar(
                role_avg,
                x="Role",
                y="Score",
                color="Role",
                title="Average Score by Role",
                range_y=[0, 100]
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        with col2:

            st.subheader("Score Distribution")

            fig3 = px.histogram(
                df,
                x="Score",
                nbins=10,
                title="Interview Score Distribution"
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

        # RECENT ACTIVITY

        st.divider()

        st.subheader("🕒 Recent Interview Activity")

        recent = df.sort_values(
            "ID",
            ascending=False
        ).head(5)

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

        # INSIGHTS

        st.subheader("Performance Insights")

        if avg >= 80:

            st.success(
                "Excellent performance! Keep practising to maintain consistency."
            )

        elif avg >= 60:

            st.info(
                "Good progress. Focus on improving technical accuracy and completeness."
            )

        else:

            st.warning(
                "Keep practising. Review your feedback and work on weaker areas."
            )

        st.caption(
            "The 70+ score rate is a project-defined benchmark, "
            "not a prediction of hiring success."
        )

    else:

        st.info(
            "Complete your first interview to see your analytics."
        )

        st.write(
            "Go to Practice Interview to generate your first AI question."
        )

    st.divider()

    st.caption(
        "Interview Copilot | AI-powered interview preparation"
    )


# ==========================================
# PRACTICE INTERVIEW
# ==========================================

elif page == "Practice Interview":

    st.title("AI Interview Practice 🎤")

    st.write(
        "Generate technical questions and receive personalized AI feedback."
    )

    role = st.selectbox(
        "Select your target role",
        [
            "AI/ML Engineer",
            "Python Developer",
            "Data Analyst",
            "Software Engineer"
        ]
    )

    level = st.selectbox(
        "Select difficulty",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    st.divider()

    # GENERATE QUESTION

    if st.button(
        "✨ Generate Interview Question",
        use_container_width=True
    ):

        with st.spinner(
            "Gemini AI is generating your question..."
        ):

            try:

                question = generate_question(
                    role,
                    level
                )

                st.session_state.question = question
                st.session_state.current_role = role
                st.session_state.answer = ""
                st.session_state.evaluation = None
                st.session_state.saved_evaluation = False

                st.rerun()

            except Exception as e:

                st.error(
                    f"Question generation failed: {e}"
                )

    # DISPLAY QUESTION

    if st.session_state.question:

        st.subheader("Your Interview Question")

        st.info(
            st.session_state.question
        )

        answer = st.text_area(
            "Write your answer below",
            key="answer",
            height=180,
            placeholder="Explain your answer in detail..."
        )

        # EVALUATE ANSWER

        if st.button(
            "🚀 Evaluate My Answer",
            use_container_width=True
        ):

            if len(answer.strip()) < 20:

                st.warning(
                    "Please provide a more detailed answer."
                )

            elif st.session_state.saved_evaluation:

                st.warning(
                    "This answer has already been evaluated. "
                    "Generate a new question to start another attempt."
                )

            else:

                with st.spinner(
                    "Gemini AI is evaluating your answer..."
                ):

                    try:

                        result = evaluate_answer(
                            st.session_state.current_role,
                            st.session_state.question,
                            answer
                        )

                        # SAVE WITH BROWSER ID

                        save_interview(
                            st.session_state.current_role,
                            st.session_state.question,
                            answer,
                            result,
                            device_id
                        )

                        st.session_state.evaluation = result
                        st.session_state.saved_evaluation = True

                        st.success(
                            "Evaluation completed and saved permanently!"
                        )

                    except Exception as e:

                        st.error(
                            f"Evaluation failed: {e}"
                        )

    # DISPLAY EVALUATION

    if st.session_state.evaluation:

        result = st.session_state.evaluation

        st.divider()

        st.subheader("📊 Your AI Evaluation")

        st.metric(
            "Overall Score",
            f'{result["score"]}/100'
        )

        cols = st.columns(4)

        for col, key in zip(
            cols,
            [
                "relevance",
                "accuracy",
                "clarity",
                "completeness"
            ]
        ):

            col.metric(
                key.title(),
                f'{result[key]}/100'
            )

        st.divider()

        st.subheader("💪 Strengths")

        for item in result["strengths"]:
            st.success(item)

        st.subheader("⚠️ Areas to Improve")

        for item in result["weaknesses"]:
            st.warning(item)

        st.subheader("💡 Improvement Suggestions")

        for item in result["suggestions"]:
            st.write("•", item)

        st.subheader("⭐ Improved Answer")

        st.write(
            result["improved_answer"]
        )


# ==========================================
# INTERVIEW HISTORY
# ==========================================

elif page == "History":

    st.title("Interview History 📚")

    if records:

        df = pd.DataFrame([
            {
                "ID": row[0],
                "Role": row[1],
                "Question": row[2],
                "Score": row[4],
                "Date": row[13]
            }
            for row in records
        ])

        # SEARCH AND FILTER

        st.subheader("🔍 Search & Filter Interviews")

        col1, col2, col3 = st.columns(3)

        with col1:

            search = st.text_input(
                "Search by question or role",
                placeholder="Enter keyword..."
            )

        with col2:

            roles = ["All"] + sorted(
                df["Role"].unique().tolist()
            )

            selected_role = st.selectbox(
                "Filter by role",
                roles
            )

        with col3:

            sort_order = st.selectbox(
                "Sort interviews",
                [
                    "Newest first",
                    "Highest score",
                    "Lowest score"
                ]
            )

        filtered_df = df.copy()

        # SEARCH

        if search:

            filtered_df = filtered_df[
                filtered_df["Question"].str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                filtered_df["Role"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        # ROLE FILTER

        if selected_role != "All":

            filtered_df = filtered_df[
                filtered_df["Role"] == selected_role
            ]

        # SORTING

        if sort_order == "Newest first":

            filtered_df = filtered_df.sort_values(
                "ID",
                ascending=False
            )

        elif sort_order == "Highest score":

            filtered_df = filtered_df.sort_values(
                "Score",
                ascending=False
            )

        elif sort_order == "Lowest score":

            filtered_df = filtered_df.sort_values(
                "Score",
                ascending=True
            )

        st.divider()

        st.subheader(
            f"Your Interviews ({len(filtered_df)})"
        )

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        # CSV EXPORT

        csv_data = filtered_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📊 Download Interview History (CSV)",
            data=csv_data,
            file_name="interview_history.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.divider()

        # INTERVIEW DETAILS

        if not filtered_df.empty:

            selected_id = st.selectbox(
                "View interview details",
                filtered_df["ID"].tolist()
            )

            selected = next(
                row for row in records
                if row[0] == selected_id
            )

            st.subheader("📋 Interview Details")

            st.write("**Role:**", selected[1])

            st.write(
                "**Question:**",
                selected[2]
            )

            st.write(
                "**Your Answer:**",
                selected[3]
            )

            st.metric(
                "Overall Score",
                f"{selected[4]}/100"
            )

            st.subheader("Performance Breakdown")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Relevance", f"{selected[5]}/100")
            col2.metric("Accuracy", f"{selected[6]}/100")
            col3.metric("Clarity", f"{selected[7]}/100")
            col4.metric("Completeness", f"{selected[8]}/100")

            st.subheader("💪 Strengths")
            st.write(selected[9])

            st.subheader("⚠️ Weaknesses")
            st.write(selected[10])

            st.subheader("💡 Suggestions")
            st.write(selected[11])

            st.subheader("⭐ Improved Answer")
            st.write(selected[12])

            # PDF EXPORT

            st.divider()

            st.subheader("Download Your Report")

            try:

                filename = generate_pdf(selected)

                with open(filename, "rb") as file:

                    pdf_data = file.read()

                st.download_button(
                    label="⬇️ Download Interview Report (PDF)",
                    data=pdf_data,
                    file_name=f"Interview_Report_{selected[0]}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as e:

                st.error(
                    f"PDF generation failed: {e}"
                )

        else:

            st.warning(
                "No interviews match your search or filters."
            )

    else:

        st.info(
            "No interviews yet in this browser. Complete your first interview!"
        )


# ==========================================
# ABOUT
# ==========================================

elif page == "About":

    st.title("About Interview Copilot")

    st.write("""
    AI-powered technical interview preparation platform.

    ### Technology Stack

    - Python
    - Streamlit
    - Google Gemini API
    - SQLite
    - Plotly
    - Pandas
    - ReportLab
    - Extra Streamlit Components

    ### Features

    - AI question generation
    - Automated answer evaluation
    - Performance analytics
    - Browser-specific interview history
    - Search and filtering
    - CSV export
    - PDF interview reports
    - Personalized improvement suggestions

    ### Project Objective

    To help candidates prepare for technical interviews
    through intelligent question generation, answer analysis
    and personalized feedback.
    """)

    st.divider()

    st.caption(
        "Interview Copilot | AI-powered interview preparation"
    )
