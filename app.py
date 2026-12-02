
import streamlit as st
from io import BytesIO
from datetime import datetime
from html import escape

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER

from database import (
    create_database,
    save_user,
    save_report,
    get_reports
)

from tools import (
    skill_analysis_tool,
    business_idea_tool,
    business_plan_tool
)


# =================================
# PAGE CONFIGURATION
# =================================

st.set_page_config(
    page_title="AI Skill Gap to Business Creator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_database()


# =================================
# PDF GENERATION
# =================================

def generate_pdf(name, skill_gaps, business_ideas, business_plan):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#2563eb"),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#2563eb"),
        spaceBefore=12,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=15,
        spaceAfter=8
    )

    story = []

    story.append(
        Paragraph(
            "AI Skill Gap to Business Creator",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Personalized Business Report",
            styles["Heading3"]
        )
    )

    story.append(Spacer(1, 15))

    sections = [
        ("User Name", name),
        ("Skill Gap Analysis", skill_gaps),
        ("Recommended Business Ideas", business_ideas),
        ("Business Plan", business_plan)
    ]

    for heading, content in sections:

        story.append(
            Paragraph(escape(str(heading)), heading_style)
        )

        safe_content = escape(str(content))
        safe_content = safe_content.replace("\n", "<br/>")

        story.append(
            Paragraph(safe_content, body_style)
        )

        story.append(Spacer(1, 12))

        story.append(
            HRFlowable(
                width="100%",
                thickness=0.5,
                color=colors.lightgrey
            )
        )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Generated on: " + datetime.now().strftime("%d-%m-%Y %H:%M"),
            styles["Italic"]
        )
    )

    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# =================================
# CUSTOM CSS
# =================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #2563eb;
}

.subtitle {
    color: #64748b;
    font-size: 17px;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: bold;
    min-height: 42px;
}

div.stDownloadButton > button {
    border-radius: 10px;
    font-weight: bold;
}

[data-testid="stMetric"] {
    background-color: rgba(37, 99, 235, 0.06);
    padding: 18px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =================================
# SIDEBAR NAVIGATION
# =================================

st.sidebar.title("🚀 AI Business Creator")

st.sidebar.caption("Turn your skills into opportunities")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Create Business Plan",
        "Previous Reports"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "AI-powered skill gap analysis and business planning."
)

st.sidebar.caption("Version 2.0")


# =================================
# DASHBOARD
# =================================

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">AI Skill Gap to Business Creator</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Transform your skills into business opportunities with AI.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "AI Analysis",
        "Available",
        "Ready"
    )

    col2.metric(
        "Business Ideas",
        "AI Powered",
        "Personalized"
    )

    col3.metric(
        "Business Plans",
        "Automated",
        "PDF Export"
    )

    st.divider()

    st.subheader("👋 Welcome!")

    st.write(
        """
        Discover your strengths, identify missing skills,
        explore business opportunities and develop a practical
        business plan with AI assistance.
        """
    )

    st.info(
        "Select **Create Business Plan** from the sidebar to get started."
    )

    st.subheader("✨ What You Can Do")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📊 Skill Gap Analysis")

        st.write(
            "Discover skills you already have and identify "
            "areas where additional learning may help."
        )

        st.markdown("### 💡 Business Ideas")

        st.write(
            "Explore business opportunities based on your "
            "skills and interests."
        )

    with col2:

        st.markdown("### 📈 Business Planning")

        st.write(
            "Generate a structured business plan using AI."
        )

        st.markdown("### 📥 PDF Reports")

        st.write(
            "Download and keep your generated business reports."
        )


# =================================
# CREATE BUSINESS PLAN
# =================================

elif page == "Create Business Plan":

    st.title("📊 Create Your Business Plan")

    st.write(
        "Enter your details to generate your personalized AI business report."
    )

    st.divider()

    with st.form("business_plan_form"):

        st.subheader("👤 Personal Information")

        name = st.text_input(
            "Your Name",
            placeholder="Enter your name"
        )

        st.subheader("🧠 Your Skills")

        skills = st.text_area(
            "Your Existing Skills",
            placeholder="Example: Python, communication, basic AI"
        )

        interests = st.text_area(
            "Your Interests",
            placeholder="Example: Technology, education, business"
        )

        st.subheader("🎯 Your Experience and Goals")

        experience = st.text_area(
            "Your Experience",
            placeholder="Describe your experience"
        )

        goal = st.text_area(
            "Your Business Goal",
            placeholder="Example: Start an AI-based business"
        )

        submitted = st.form_submit_button(
            "🚀 Generate Business Plan",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not all([
            name.strip(),
            skills.strip(),
            interests.strip(),
            experience.strip(),
            goal.strip()
        ]):

            st.warning(
                "Please complete all fields before generating your report."
            )

        else:

            try:

                with st.spinner("🔍 Analysing your skills..."):

                    skill_gaps = skill_analysis_tool(
                        skills,
                        interests,
                        experience,
                        goal
                    )

                with st.spinner("💡 Generating business ideas..."):

                    business_ideas = business_idea_tool(
                        skills,
                        interests,
                        experience,
                        goal
                    )

                with st.spinner("📈 Creating your business plan..."):

                    business_plan = business_plan_tool(
                        business_ideas,
                        skills,
                        goal
                    )

                user_id = save_user(
                    name,
                    skills,
                    interests
                )

                save_report(
                    user_id,
                    str(skill_gaps),
                    str(business_ideas),
                    str(business_plan)
                )

                st.success(
                    "Your business plan was generated and saved successfully!"
                )

                st.divider()

                st.header("📊 Your Skill Gap Analysis")

                st.markdown(str(skill_gaps))

                st.divider()

                st.header("💡 Recommended Business Ideas")

                st.markdown(str(business_ideas))

                st.divider()

                st.header("📈 Your Business Plan")

                st.markdown(str(business_plan))

                st.divider()

                pdf_file = generate_pdf(
                    name,
                    skill_gaps,
                    business_ideas,
                    business_plan
                )

                st.download_button(
                    label="📥 Download Business Report PDF",
                    data=pdf_file,
                    file_name="AI_Business_Report.pdf",
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True
                )

                st.info(
                    f"Your User ID is: {user_id}. "
                    "Save this ID to access your previous reports."
                )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )

                st.info(
                    "Check your API configuration, database and terminal error messages."
                )


# =================================
# PREVIOUS REPORTS
# =================================

elif page == "Previous Reports":

    st.title("📂 Previous Reports")

    st.write(
        "View and download your previously generated business reports."
    )

    st.divider()

    user_id = st.number_input(
        "Enter your User ID",
        min_value=1,
        step=1
    )

    if st.button(
        "🔍 View Previous Reports",
        type="primary"
    ):

        try:

            reports = get_reports(int(user_id))

            if reports:

                st.success(
                    f"{len(reports)} report(s) found!"
                )

                for report in reports:

                    with st.expander(
                        f"📄 Report #{report[0]} - {report[4]}"
                    ):

                        st.subheader("📊 Skill Gap Analysis")

                        st.markdown(str(report[1]))

                        st.divider()

                        st.subheader("💡 Business Ideas")

                        st.markdown(str(report[2]))

                        st.divider()

                        st.subheader("📈 Business Plan")

                        st.markdown(str(report[3]))

                        st.divider()

                        old_pdf = generate_pdf(
                            "Saved User",
                            report[1],
                            report[2],
                            report[3]
                        )

                        st.download_button(
                            label="📥 Download This Report",
                            data=old_pdf,
                            file_name=f"Business_Report_{report[0]}.pdf",
                            mime="application/pdf",
                            key=f"download_{report[0]}"
                        )

            else:

                st.info(
                    "No previous reports found for this user ID."
                )

        except Exception as e:

            st.error(
                f"Unable to retrieve reports: {e}"
            )
