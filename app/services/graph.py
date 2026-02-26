from langgraph.graph import StateGraph, END
from typing import TypedDict, Dict
from app.agents.segregator import classify_pages
from app.agents.id_agent import extract_identity
from app.agents.discharge_agent import extract_discharge
from app.agents.bill_agent import extract_bill

class ClaimState(TypedDict):
    claim_id: str
    pages: Dict[int, str]
    classification: Dict[int, str]
    identity_data: dict
    discharge_data: dict
    bill_data: dict


def segregator_node(state: ClaimState):
    classification = classify_pages(state["pages"])
    state["classification"] = classification
    return state


def extraction_node(state: ClaimState):
    identity_text = ""
    discharge_text = ""
    bill_text = ""

    for page_no, doc_type in state["classification"].items():
        if doc_type == "identity_document":
            identity_text += state["pages"][page_no]

        elif doc_type == "discharge_summary":
            discharge_text += state["pages"][page_no]

        elif doc_type == "itemized_bill":
            bill_text += state["pages"][page_no]

    if identity_text:
        state["identity_data"] = extract_identity(identity_text)

    if discharge_text:
        state["discharge_data"] = extract_discharge(discharge_text)

    if bill_text:
        state["bill_data"] = extract_bill(bill_text)

    return state


def aggregator_node(state: ClaimState):
    return {
        "claim_id": state["claim_id"],
        "identity": state.get("identity_data", {}),
        "discharge_summary": state.get("discharge_data", {}),
        "itemized_bill": state.get("bill_data", {})
    }


def run_claim_graph(claim_id: str, pages: dict):
    workflow = StateGraph(ClaimState)

    workflow.add_node("segregator", segregator_node)
    workflow.add_node("extraction", extraction_node)
    workflow.add_node("aggregator", aggregator_node)

    workflow.set_entry_point("segregator")
    workflow.add_edge("segregator", "extraction")
    workflow.add_edge("extraction", "aggregator")
    workflow.add_edge("aggregator", END)

    app = workflow.compile()

    result = app.invoke({
        "claim_id": claim_id,
        "pages": pages,
        "classification": {},
        "identity_data": {},
        "discharge_data": {},
        "bill_data": {}
    })

    return result