import json
from app.services.llm_service import call_llm

def extract_discharge(text: str) -> dict:
    prompt = f"""
Extract:
- diagnosis
- admission_date
- discharge_date
- doctor_name

Text:
{text}

Return JSON.
"""
    response = call_llm(prompt)
    return json.loads(response)