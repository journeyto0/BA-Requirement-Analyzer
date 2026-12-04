import unittest
from unittest.mock import patch

from analyzer import (
    DEFAULT_MODEL,
    analysis_to_markdown,
    analyze_requirements,
    parse_analysis_response,
)


VALID_ANALYSIS = {
    "problem_statement": "Patients need a reliable way to book appointments.",
    "functional_requirements": [
        {
            "id": "FR-1",
            "description": "Allow appointment booking.",
            "priority": "Must",
            "source_note": "Book online",
        }
    ],
    "non_functional_requirements": [],
    "user_stories": [
        {
            "id": "US-1",
            "story": "As a patient, I want to book a visit.",
            "acceptance_criteria": ["Given a slot, when I book, then it is confirmed."],
            "source_note": "Patients should book",
        }
    ],
    "conflicts": ["Booking horizon is 30 or 60 days."],
    "duplicates": [],
    "missing_information": ["What is the cancellation window?"],
    "traceability_matrix": [
        {
            "source_note": "Patients should book",
            "requirement_ids": ["FR-1"],
            "user_story_ids": ["US-1"],
        }
    ],
}


class AnalyzerTests(unittest.TestCase):
    def test_parse_valid_analysis(self):
        import json

        self.assertEqual(parse_analysis_response(json.dumps(VALID_ANALYSIS)), VALID_ANALYSIS)

    def test_parse_rejects_invalid_json(self):
        with self.assertRaisesRegex(ValueError, "valid JSON"):
            parse_analysis_response("not json")

    def test_parse_rejects_missing_sections(self):
        with self.assertRaisesRegex(ValueError, "problem_statement"):
            parse_analysis_response("{}")

    def test_markdown_export_contains_analysis_sections(self):
        markdown = analysis_to_markdown(VALID_ANALYSIS)
        self.assertIn("## Functional Requirements", markdown)
        self.assertIn("## Conflicts", markdown)
        self.assertIn("## Missing Information", markdown)
        self.assertIn("| Source note | Requirement IDs | User story IDs |", markdown)
        self.assertIn("FR-1", markdown)

    @patch("analyzer.urllib.request.urlopen")
    def test_analysis_sends_authenticated_request_to_groq(self, mock_urlopen):
        import json
        from unittest.mock import MagicMock

        response = MagicMock()
        response.read.return_value = json.dumps(
            {"choices": [{"message": {"content": json.dumps(VALID_ANALYSIS)}}]}
        ).encode()
        mock_urlopen.return_value.__enter__.return_value = response

        result = analyze_requirements("Book an appointment", "test-api-key")

        self.assertEqual(result, VALID_ANALYSIS)
        request = mock_urlopen.call_args.args[0]
        scheme, key = request.get_header("Authorization").split(" ", 1)
        self.assertEqual(scheme, "Bearer")
        self.assertEqual(key, "test-api-key")
        payload = json.loads(request.data)
        self.assertEqual(payload["model"], DEFAULT_MODEL)
        self.assertEqual(payload["response_format"], {"type": "json_object"})

    def test_analysis_requires_notes_and_api_key(self):
        with self.assertRaisesRegex(ValueError, "stakeholder notes"):
            analyze_requirements("", "test-api-key")
        with self.assertRaisesRegex(ValueError, "API key"):
            analyze_requirements("Book an appointment", "")


if __name__ == "__main__":
    unittest.main()
