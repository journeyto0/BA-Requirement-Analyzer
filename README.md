# Business Analyst Requirements Analyzer

The Business Analyst Requirements Analyzer converts unstructured stakeholder input into a structured, preliminary requirements analysis. It is designed to support business analysts in consolidating information from meetings, emails, messaging platforms, and calls before conducting formal stakeholder review.

**Live application:** [analyzer-requirement.streamlit.app](https://analyzer-requirement.streamlit.app/)

## Business context

Requirements are frequently distributed across conversations and documents. This can lead to omissions, duplication, inconsistent records, and unresolved conflicts or assumptions. The application uses a language model to organize source notes into a consistent draft for review.

The tool supports requirements discovery and analysis; it does not replace stakeholder interviews, business decision-making, or professional analysis and validation.

## Analysis outputs

Based on the supplied notes, the application generates:

- A short problem statement
- Functional requirements with IDs and priorities
- Non-functional requirements
- User stories
- Conflicting or inconsistent statements
- Missing information requiring clarification

AI-generated results may be incomplete or inaccurate. Treat them as draft analysis: verify each item against its source, validate priorities and business rules, and resolve open questions with the relevant stakeholders.

## Requirements elicitation workflow

1. **Identify stakeholders and objectives.** Document the relevant stakeholders, the business problem, and the intended outcomes.
2. **Consolidate source material.** Gather meeting notes, correspondence, process documents, support feedback, and stakeholder messages. Preserve attribution and source context where possible.
3. **Record requirement details.** Capture actors, triggers, expected behavior, constraints, measurable values, dates, exceptions, and applicable business rules. Record conflicting statements independently rather than selecting a preferred interpretation.
4. **Document uncertainty.** Identify unresolved decisions, decision owners, and target dates. Do not replace missing information with assumptions.
5. **Analyze and validate.** Submit the notes for analysis, review the draft with stakeholders, trace findings to their sources, and record approved requirements in the team's designated source of truth.

The application includes sample hospital appointment notes to demonstrate analysis of incomplete and conflicting input.

## Using the application

1. Open the [deployed application](https://analyzer-requirement.streamlit.app/).
2. Enter a Groq API key in the sidebar.
3. Paste the source notes into the input field, or load the sample data.
4. Select **Analyze Requirements** and review the generated analysis.
5. Select **Download Full Report as .txt** to export the report.

The application accesses the `openai/gpt-oss-120b` model through Groq. Users provide the API key at runtime; it is not stored in this repository. Do not submit confidential or sensitive information unless its disclosure to the external AI provider is authorized and complies with your organization's policies.

## Local setup

### Prerequisites

- Python 3
- A Groq API key

From the repository root, create and activate a virtual environment:

```bash
python -m venv .venv
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies and launch the Streamlit application:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL provided by Streamlit and enter a Groq API key in the sidebar.

## Deployment on Streamlit Community Cloud

1. Push the project to a GitHub repository accessible to Streamlit Community Cloud.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) and create an application.
3. Select the repository and deployment branch, then specify `app.py` as the main file.
4. Deploy the application. Streamlit installs the dependencies listed in `requirements.txt`.
5. Open the deployed application and provide a Groq API key in the sidebar to run an analysis.

The application requests the API key from the user at runtime, so it does not need to be configured as a deployment secret. Never commit API keys to the repository.

## Repository structure

- `app.py` — Streamlit interface, sample input, analysis prompt, Groq API integration, and report export.
- `requirements.txt` — Python dependencies for the application.
- `ai_requirement_analyzer.py` — Colab notebook export used to experiment with Groq models and analysis prompts; it is not the Streamlit entry point.

## Limitations

- The model and analysis instructions are defined in `app.py`; the application does not currently provide interface-level configuration for the output structure.
- Analysis quality depends on the completeness and accuracy of the source notes. Generated results require human review and may need correction.
- Analysis availability is subject to Groq service availability, model access, and account usage limits. If a request fails, verify the API key and account limits before retrying.
