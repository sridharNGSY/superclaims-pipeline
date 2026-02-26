import json
import re
from app.services.llm_service import call_llm


def safe_json_parse(response: str) -> dict:
    """
    Extract JSON object safely from LLM response.
    """
    match = re.search(r"\{.*\}", response, re.DOTALL)
    if not match:
        raise ValueError("No valid JSON found in LLM response")

    return json.loads(match.group())


def extract_identity(text: str) -> dict:
    prompt = f"""
You are a medical document extraction system.

Extract the following fields:
- patient_name
- dob
- id_number
- policy_number

If any field is missing, return empty string.

Text:
{text}

Return STRICT JSON only in this format:
{{
  "patient_name": "",
  "dob": "",
  "id_number": "",
  "policy_number": ""
}}
"""

    response = call_llm(prompt)
    return safe_json_parse(response)