import json
from app.services.llm_service import call_llm

DOCUMENT_TYPES = [
    "claim_forms",
    "cheque_or_bank_details",
    "identity_document",
    "itemized_bill",
    "discharge_summary",
    "prescription",
    "investigation_report",
    "cash_receipt",
    "other"
]

def classify_pages(pages: dict) -> dict:
    classification = {}

    for page_no, text in pages.items():
        prompt = f"""
Classify this page into one of:
{DOCUMENT_TYPES}

Page Content:
{text}

Return JSON like:
{{ "type": "document_type" }}
"""

        response = call_llm(prompt)
        parsed = json.loads(response)

        classification[page_no] = parsed["type"]

    return classification