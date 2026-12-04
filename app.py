import streamlit as st

from analyzer import (
    DEFAULT_MODEL,
    analysis_to_markdown,
    analyze_requirements,
    get_configured_api_key,
)


SAMPLE_NOTES = """City Care Hospital — appointment booking notes from discovery

- Patients should book, reschedule, or cancel appointments online with a doctor.
- Reception says phone bookings must remain available for patients who cannot use the website.
- The operations lead says appointments can be booked up to 30 days ahead; the clinic manager says 60 days.
- A patient must not hold two appointments for the same doctor and time. The receptionist says duplicate requests sometimes arrive from the website and phone at once.
- Send a confirmation by SMS or email after a booking. Reminder timing and the preferred channel have not been agreed.
- Patients want to see available doctors by specialty and location. The notes do not say whether doctor profiles or fees should be shown.
- Cancellations should release the slot, but the permitted cancellation window and late-cancellation policy are undecided.
- The system should be easy to use on mobile and protect patient information. No performance target, retention period, or accessibility standard was provided.
- Urgent and emergency care is outside the booking discussion; nobody has defined how those requests should be routed.
"""

st.set_page_config(page_title="Requirements Analyzer", page_icon="📝", layout="wide")
st.title("AI-Powered Requirements Analyzer")
st.caption(
    "Turn meeting notes, emails, and chat messages into a structured first draft "
    "for stakeholder review."
)

with st.sidebar:
    st.header("Analysis settings")
    st.write(f"Model: `{DEFAULT_MODEL}`")
    api_key = get_configured_api_key()
    if not api_key:
        api_key = st.text_input("Groq API key", type="password")
    st.caption("Your key is used only for the API request and is not saved by this app.")
    st.warning("Do not paste real patient-identifiable or other sensitive data into this demo.")

st.subheader("Stakeholder notes")
notes = st.text_area(
    "Paste rough requirements from meetings, email, or chat",
    value=SAMPLE_NOTES,
    height=300,
    help="The sample is a fictional City Care Hospital appointment-booking case study.",
)

if st.button("Analyze requirements", type="primary"):
    try:
        with st.spinner("Organizing notes and checking for gaps…"):
            st.session_state["analysis"] = analyze_requirements(notes, api_key)
    except (ValueError, RuntimeError) as exc:
        st.error(str(exc))

analysis = st.session_state.get("analysis")
if analysis:
    st.divider()
    st.subheader("Analysis results")
    st.markdown("### Problem Statement")
    st.write(analysis["problem_statement"])

    functional, nonfunctional = st.tabs(
        ["Functional Requirements", "Non-Functional Requirements"]
    )
    with functional:
        st.dataframe(analysis["functional_requirements"], use_container_width=True, hide_index=True)
    with nonfunctional:
        st.dataframe(
            analysis["non_functional_requirements"], use_container_width=True, hide_index=True
        )

    st.markdown("### User Stories and Acceptance Criteria")
    for story in analysis["user_stories"]:
        if isinstance(story, dict):
            with st.expander(f"{story.get('id', 'User Story')}: {story.get('story', '')}"):
                st.markdown("**Acceptance criteria**")
                for criterion in story.get("acceptance_criteria", []):
                    st.markdown(f"- {criterion}")
                if story.get("source_note"):
                    st.caption(f"Source: {story['source_note']}")
        else:
            st.write(story)

    col1, col2 = st.columns(2)
    for column, title, field in (
        (col1, "Conflicts", "conflicts"),
        (col2, "Duplicates", "duplicates"),
    ):
        with column:
            st.markdown(f"### {title}")
            if analysis[field]:
                for finding in analysis[field]:
                    st.markdown(f"- {finding}")
            else:
                st.caption("None identified.")

    st.markdown("### Missing Information")
    if analysis["missing_information"]:
        for question in analysis["missing_information"]:
            st.markdown(f"- {question}")
    else:
        st.caption("None identified.")

    st.markdown("### Traceability Matrix")
    st.dataframe(analysis["traceability_matrix"], use_container_width=True, hide_index=True)
    st.download_button(
        "Download analysis as Markdown",
        data=analysis_to_markdown(analysis),
        file_name="requirements-analysis.md",
        mime="text/markdown",
    )
