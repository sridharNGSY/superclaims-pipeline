import json
from app.services.llm_service import call_llm

def extract_bill(text: str) -> dict:
    prompt = f"""
Extract all bill items with:
- item_name
- cost

Also calculate total_amount.

Text:
{text}

Return JSON:
{{
 "items": [],
 "total_amount": ""
}}
"""
    response = call_llm(prompt)
    return json.loads(response)