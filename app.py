import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI-Powered Requirements Analyzer", layout="wide")

st.title("AI-Powered Requirements Analyzer")
st.write(
    "Convert messy stakeholder notes into clean BRD, Requirements, "
    "User Stories & Conflicts."
)

# Sidebar - API Key
st.sidebar.header("Settings")
api_key = st.sidebar.text_input(
    "Enter Groq API Key",
    type="password",
    help="Generate free API key on sign-in Groq",
)
st.sidebar.write("Model: openai/gpt-oss-120b (Locked)")
st.sidebar.write("Cost: 100% Free - Groq Free Tier")

# Sample Data - Hospital
st.subheader("1. Input Messy Requirements")

sample_data = """MEETING NOTES — (OPERATIONS REVIEW — Tuesday, 11:15 AM):
Front desk: We usually get 45-55 appointments per day. Last week's sheet shows 51 booked, 8 no-shows and 6 cancellations; the monthly report says the average is 11 no-shows. Walk-ins are sometimes added at closing, so totals may be off.
Reception: दो patients को पिछले Friday 10:30 AM का same slot मिल गया था। एक ने UPI से pay किया था, दूसरे की booking phone पर की थी। बाद में पता चला कि doctor की availability update नहीं हुई थी.
Clinic manager: Launch in 8 weeks, preferably before the next billing cycle. Budget approval is still pending. First release may cover one branch; another note says both branches must launch together.
Doctor representative: Follow-up is 10 minutes; first consultation usually 20 minutes, sometimes 30. Reception currently books everyone into 15-minute slots. Late patients: 10 minutes के बाद booking cancel नहीं करनी है automatically; doctor से पूछना पड़ेगा.

EMAIL — “Online booking and reminders” (forwarded; older policy attached)
Patients should book online and pay by UPI or card. Reception still accepts cash for walk-ins. One message says payment must complete before a slot is held; another says hold the slot for 10 minutes while payment is pending. If money is deducted but confirmation fails, who verifies the gateway and restores the booking?
Send reminders 24 hours before the visit and again on appointment day. For early appointments, “morning reminder” could arrive after travel has started. SMS was requested for all patients; clinic staff prefer WhatsApp. Patients should be able to opt out, but the opt-out process is not defined.
Admin can add doctors and change clinic hours. Doctors asked to block their own leave. Admin says doctors must not edit another doctor's schedule. Need separate permissions?

【entity-WHATSAPP¦canonical_name=WhatsApp】 STAFF CHAT — messages copied from two days
“2 slots emergency ke liye rakhna.” Is that 2 per doctor, per branch, or total per day? Unused slots release at 9 AM? No decision.
“Internet gaya tha, paper register pe booking ki.” Later, the online system showed the same slot as available. Reception needs a way to enter offline bookings later without overwriting newer appointments.
Daily report चाहिए: booked, checked-in, completed, cancelled, no-show, refunds, and amount collected. Finance wants Excel; manager asked for CSV too. Existing spreadsheet uses different doctor-name spellings and date formats.
Patient data should be private. Don't include diagnosis or visit reason in reminder messages. Access should depend on role; audit log retention period and deletion policy are undecided.

CANCELLATION POLICY — conflicting sources
Website draft: full refund when cancelled at least 2 hours before appointment.
Reception printout: 24 hours for a full refund.
Finance email: late cancellation refund is 50%; clinic manager says “case by case”. Which policy is approved, and should refund timing differ for UPI/card?

LANGUAGE & ACCESSIBILITY NOTES
Reception: कई elderly patients English form भरने में help मांगते हैं. Hindi instructions would help, but medical terms should be reviewed by staff—not translated automatically without review.
Product note: launch UI in English and Hindi? One request also mentions Gujarati, but no launch approval. Should patients choose language themselves? Should reminders and exported reports follow the same language setting?
Some patients book for a family member using a shared phone number. Patient name and account holder may not match.

OPEN QUESTIONS FROM FOLLOW-UP
Does phase one include insurance details or only appointment booking?
Can patients reschedule themselves, and how many times?
What is the required uptime / response time? “Fast” is not measurable.
Who approves translated medical text, refund rules, and the final launch date?
"""

if st.button("Load Hospital Sample Data"):
    st.session_state["messy_input"] = sample_data

messy_input = st.text_area(
    "Paste messy notes here (Meeting / Email / WhatsApp / Call)",
    value = st.session_state.get("messy_input", ""),
    height = 350,
)

# Master Prompt
MASTER_PROMPT = """
You are a Senior Business Analyst with 10 years experience.

From the messy notes below, do:
1. Write Problem Statement in 4 lines, explain why and what is FR,NFR why it needed?
2. Extract 8 Functional Requirements (FR) with ID, Priority Critical/High/Medium/Low
3. Extract 4 Non-Functional Requirements (NFR)
4. Create 5 Real User Stories in format: As a [user], I want [feature] so that [benefit]
5. Find 3 Real Life Conflicts
6. Find 3 Necessary Missing Info - mark as [NEEDS URGENT CLARIFICATION] - Do NOT assume.

Strict Rules:
1. Do NOT merge 2 different requirements into 1. Example: Admin managing doctors is DIFFERENT from Doctor managing own availability. List them separately.
2. Capture ALL business rules with numbers: Appointment duration, Late arrival rule, Cancellation window, Emergency slot count. If a number is missing, mark as [NEEDS CLARIFICATION].
3. Check for Scope vs Time vs Budget conflict: If any new feature like AI Chatbot is requested, compare it with 2-month deadline and limited budget and flag as Conflict if it does not fit.
"""

# Analyze Requirements
if st.button("Analyze Requirements"):
    if not api_key:
        st.error("Please enter Groq API Key in sidebar.")
    elif not messy_input:
        st.error("Please paste requirements or load sample data.")
    else:
        try:
            with st.spinner(
                "Analyzing with AI... Finding requirements, conflicts & "
                "missing info... This takes 10-15 seconds."
            ):
                client = Groq(api_key=api_key)

                full_prompt = MASTER_PROMPT + "\n\nMessy Notes:\n" + messy_input

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a Senior Business Analyst.",
                        },
                        {"role": "user", "content": full_prompt},
                    ],
                )

                result = response.choices[0].message.content

                # Save result for later display/export in text format 
                st.session_state["ai_result"] = result

                st.success("Analysis Complete!")
                st.subheader("2. AI Analysis Result")
                st.markdown(result)
                st.download_button(
                    label="Download Full Report as .txt",
                    data=result,
                    file_name="BRD-Analysis.txt",
                    mime="text/plain",
                )

        except Exception as e:
            st.error(f"Error: {e}")
            st.info(
                "Tip: Check if your Groq API Key is correct. If you see an error. "
                "quota error, wait 60 seconds and try again. Free tier has limits."
            )
```
