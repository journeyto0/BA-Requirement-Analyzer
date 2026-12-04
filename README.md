# AI-Powered Requirements Analyzer

Convert unstructured stakeholder notes from meetings, emails, and chat into a
reviewable first draft of business requirements. The app uses Streamlit and the
Groq API with `openai/gpt-oss-120b`.

## What it produces

- A concise problem statement
- Functional and non-functional requirements with priority and source notes
- User stories with acceptance criteria
- Potential conflicts and duplicate requirements
- Missing information and questions for stakeholders
- A traceability matrix connecting source notes, requirements, and user stories
- A downloadable Markdown report

The analysis is a starting point for business analyst and stakeholder review; it
does not replace validation or approval by the project team.

## Requirements

- Python 3.10 or later
- A Groq API key with access to `openai/gpt-oss-120b`

Groq may offer free API usage, but quotas and availability depend on its current
plans and terms.

Install the Python dependency:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Configure and run

Set the API key as an environment variable:

```bash
export GROQ_API_KEY="your-groq-api-key"
streamlit run app.py
```

Alternatively, start the app without the environment variable and enter the key
in the sidebar. The app does not save that key. Do not commit API keys or enter
real patient-identifiable or other sensitive information; the sample case study
uses fictional requirements.

## City Care Hospital case study

The app opens with fictional discovery notes for a hospital appointment-booking
system. The notes cover online and phone booking, conflicting 30- and 60-day
booking horizons, simultaneous duplicate requests, reminders, cancellations,
mobile usability, privacy, and undefined urgent-care routing. Use **Analyze
requirements** to see how these become draft requirements, stories, issues, and
traceability links. Replace the sample with your own sanitized notes to analyze
another project.

## Run tests

The focused unit tests use Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests
```

The tests do not call the Groq API.
