
"""Main Streamlit application for MeetWise AI."""

import streamlit as st

from modules.text_processor import process_transcript
from modules.summarizer import generate_summary
from modules.action_extractor import extract_action_items
from modules.decision_extractor import extract_decisions
from modules.deadline_detector import detect_deadlines
from modules.issue_detector import detect_issues
from modules.email_generator import generate_followup_email

from ai_engine.predictor import predict_category

from database.db_manager import (
    create_database,
    save_meeting,
    get_all_meetings
)

from utils.pdf_generator import generate_pdf


# PAGE CONFIGURATION
st.set_page_config(
    page_title="MeetWise AI",
    page_icon="📋",
    layout="wide"
)

create_database()


# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

header {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #14243A;
}

[data-testid="stSidebar"] * {
    color: white;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #14243A;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
}

.section-title {
    color: #14243A;
    font-size: 23px;
    font-weight: 700;
}

.info-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    margin-bottom: 12px;
}

.metric-number {
    font-size: 28px;
    font-weight: 800;
    color: #1D4E89;
}

.metric-label {
    font-size: 13px;
    color: #64748B;
}

.stButton > button {
    background-color: #1D4E89;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #14243A;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:

    st.markdown("# 📋 MeetWise AI")
    st.caption("INTELLIGENT MEETING ASSISTANT")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "New Meeting", "Meeting History"]
    )

    st.divider()

    st.caption("Turn conversations into clear outcomes.")


# HEADER
st.markdown(
    '<div class="main-title">MeetWise AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent meeting minutes assistant</div>',
    unsafe_allow_html=True
)

st.divider()


# LOAD MEETINGS
meetings = get_all_meetings()


# DASHBOARD
if page == "Dashboard":

    st.markdown(
        '<div class="section-title">Welcome to your Dashboard</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Manage your meetings, generate minutes and keep track "
        "of important decisions and responsibilities."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            f'<div class="info-card"><div class="metric-number">'
            f'{len(meetings)}</div><div class="metric-label">'
            f'Total Meetings</div></div>',
            unsafe_allow_html=True
        )

    total_actions = sum(
        len(meeting["action_items"]) for meeting in meetings
    )

    with col2:

        st.markdown(
            f'<div class="info-card"><div class="metric-number">'
            f'{total_actions}</div><div class="metric-label">'
            f'Total Action Items</div></div>',
            unsafe_allow_html=True
        )

    total_decisions = sum(
        len(meeting["decisions"]) for meeting in meetings
    )

    with col3:

        st.markdown(
            f'<div class="info-card"><div class="metric-number">'
            f'{total_decisions}</div><div class="metric-label">'
            f'Total Decisions</div></div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("What can MeetWise AI do?")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
        <h3>📄 Meeting Summaries</h3>
        <p>Generate concise summaries from meeting transcripts.</p>
        </div>

        <div class="info-card">
        <h3>✅ Action Items</h3>
        <p>Identify assigned tasks and responsible people.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
        <h3>🎯 Key Decisions</h3>
        <p>Identify important decisions made during meetings.</p>
        </div>

        <div class="info-card">
        <h3>📅 Important Dates</h3>
        <p>Detect dates and deadlines mentioned in discussions.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Recent Meetings")

    if meetings:

        for meeting in meetings[:3]:

            with st.expander(meeting["title"]):

                st.write("**Date:**", meeting["created_at"])
                st.write("**Summary:**", meeting["summary"])

    else:

        st.info("No meetings available yet. Create your first meeting!")


# NEW MEETING
elif page == "New Meeting":

    st.subheader("📄 Create New Meeting Minutes")

    st.write(
        "Upload your meeting transcript and let MeetWise AI "
        "analyse the discussion."
    )

    meeting_title = st.text_input(
        "Meeting Title",
        placeholder="Enter your meeting title"
    )

    uploaded_file = st.file_uploader(
        "Upload Meeting Transcript",
        type=["txt"]
    )

    if st.button("Generate Meeting Minutes", type="primary"):

        if uploaded_file is None:

            st.warning("Please upload a meeting transcript.")

        elif not meeting_title.strip():

            st.warning("Please enter a meeting title.")

        else:

            try:

                transcript = uploaded_file.getvalue().decode("utf-8")

                if not transcript.strip():

                    st.warning("The uploaded transcript is empty.")

                else:

                    with st.spinner("Analysing your meeting..."):

                        result = process_transcript(transcript)

                        # ML SENTENCE CLASSIFICATION
                        classifications = []

                        transcript_title = (
                            result["cleaned_text"].splitlines()[0].strip()
                        )

                        for sentence in result["sentences"]:

                            if (
                                sentence.strip().casefold()
                                == transcript_title.casefold()
                            ):
                                continue

                            prediction = predict_category(sentence)
                            classifications.append(prediction)

                        # EXISTING PROCESSING MODULES
                        summary = generate_summary(result["sentences"])

                        actions = extract_action_items(
                            result["sentences"]
                        )

                        decisions = extract_decisions(
                            result["sentences"]
                        )

                        deadlines = detect_deadlines(
                            result["sentences"]
                        )

                        issue_results = detect_issues(
                            result["sentences"]
                        )

                        issues = issue_results["issues"]
                        risks = issue_results["risks"]

                        # SAVE MEETING
                        save_meeting(
                            meeting_title,
                            transcript,
                            summary,
                            actions,
                            decisions,
                            deadlines
                        )

                        # GENERATE PDF
                        pdf_path = generate_pdf(
                            meeting_title,
                            summary,
                            actions,
                            decisions,
                            deadlines,
                            issues=issues,
                            risks=risks
                        )

                        with open(pdf_path, "rb") as pdf_file:

                            pdf_data = pdf_file.read()

                        # STORE RESULTS
                        st.session_state["meeting_result"] = {

                            "title": meeting_title,

                            "summary": summary,

                            "actions": actions,

                            "decisions": decisions,

                            "deadlines": deadlines,

                            "issues": issues,

                            "risks": risks,

                            "classifications": classifications,

                            "email": generate_followup_email(
                                meeting_title,
                                summary,
                                actions,
                                decisions,
                                deadlines,
                                issues
                            ),

                            "pdf": pdf_data
                        }

                    st.success(
                        "Meeting minutes generated successfully!"
                    )

            except UnicodeDecodeError:

                st.error(
                    "Please upload a UTF-8 encoded text file."
                )

            except Exception as error:

                st.error(f"Something went wrong: {error}")


    # DISPLAY GENERATED RESULTS
    if "meeting_result" in st.session_state:

        data = st.session_state["meeting_result"]

        st.divider()

        st.subheader("📋 Generated Meeting Minutes")


        # 1. MEETING SUMMARY
        st.markdown("### 1. Meeting Summary")

        st.markdown(
            f'<div class="info-card">{data["summary"]}</div>',
            unsafe_allow_html=True
        )


        # 2. ACTION ITEMS
        st.markdown("### 2. Action Items")

        if data["actions"]:

            st.table(data["actions"])

        else:

            st.info("No action items identified.")


        # 3. KEY DECISIONS
        st.markdown("### 3. Key Decisions")

        if data["decisions"]:

            for decision in data["decisions"]:

                st.write("✓", decision)

        else:

            st.info("No decisions identified.")


        # 4. AI SENTENCE CLASSIFICATION
        st.markdown("### 4. AI Sentence Classification")

        if data.get("classifications"):

            classification_table = []

            for item in data["classifications"]:

                classification_table.append({

                    "Meeting Sentence": item["sentence"],

                    "Predicted Category": item["category"].capitalize(),

                    "Confidence": f'{item["confidence"]}%'

                })

            st.table(classification_table)

        else:

            st.info("No sentence classifications available.")


        # 5. IMPORTANT DATES
        st.markdown("### 5. Important Dates")

        if data["deadlines"]:

            for deadline in data["deadlines"]:

                st.write(
                    f"📅 **{deadline['date']}** - "
                    f"{deadline['sentence']}"
                )

        else:

            st.info("No dates identified.")


        # 6. UNRESOLVED ISSUES
        st.markdown("### 6. Unresolved Issues")

        if data.get("issues"):

            for issue in data["issues"]:

                st.warning(f"⚠️ {issue}")

        else:

            st.success("No unresolved issues detected.")


        # 7. RISK ANALYSIS
        st.markdown("### 7. Risk Analysis")

        if data.get("risks"):

            for risk in data["risks"]:

                st.error(f"🚨 {risk}")

        else:

            st.success("No potential risks detected.")


        # 8. SMART FOLLOW-UP EMAIL
        st.markdown("### 8. Smart Follow-Up Email")

        email_content = data.get("email", "")

        if email_content:

            st.text_area(
                "Generated Follow-Up Email",
                value=email_content,
                height=350
            )

            st.download_button(
                label="Download Follow-Up Email",
                data=email_content,
                file_name="meeting_followup_email.txt",
                mime="text/plain",
                key="email_download"
            )

        else:

            st.info("No follow-up email available.")


        st.divider()

        # DOWNLOAD PDF
        st.download_button(
            label="📥 Download Meeting Minutes PDF",
            data=data["pdf"],
            file_name="MeetWise_Meeting_Minutes.pdf",
            mime="application/pdf"
        )


# MEETING HISTORY
elif page == "Meeting History":

    st.subheader("📚 Previous Meetings")

    st.write("View your previously saved meeting records.")

    if meetings:

        search = st.text_input(
            "Search Meetings",
            placeholder="Search by meeting title..."
        )

        filtered_meetings = [

            meeting for meeting in meetings

            if search.lower() in meeting["title"].lower()

        ]

        if filtered_meetings:

            for meeting in filtered_meetings:

                with st.expander(
                    f"📄 {meeting['title']} | {meeting['created_at']}"
                ):

                    st.markdown("### Meeting Summary")

                    st.write(meeting["summary"])

                    st.markdown("### Action Items")

                    if meeting["action_items"]:

                        st.table(meeting["action_items"])

                    else:

                        st.info("No action items identified.")

                    st.markdown("### Key Decisions")

                    if meeting["decisions"]:

                        for decision in meeting["decisions"]:

                            st.write("✓", decision)

                    else:

                        st.info("No decisions identified.")

                    st.markdown("### Important Dates")

                    if meeting["deadlines"]:

                        for deadline in meeting["deadlines"]:

                            st.write(
                                f"📅 {deadline.get('date', 'Date unavailable')} - "
                                f"{deadline.get('sentence', 'No additional details available')}"
                            )

                    else:

                        st.info("No dates identified.")

        else:

            st.info("No matching meetings found.")

    else:

        st.info("No previous meetings saved yet.")


# FOOTER
st.divider()

st.markdown(
    "<center><small>MeetWise AI | Intelligent Meeting Management</small></center>",
    unsafe_allow_html=True
)