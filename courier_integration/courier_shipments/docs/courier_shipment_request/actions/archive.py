"""Action handler seed for courier_shipment_request:archive."""

from __future__ import annotations


DOC_ID = "courier_shipment_request"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['courier_account', 'courier_tracking_event', 'shipment_record', 'delivery_confirmation'], 'borrowed_fields': ['shipment/recipient details from shipment_record', 'carrier context from courier_account'], 'inferred_roles': ['operations coordinator']}, 'actors': ['operations coordinator'], 'action_actors': {'create': ['operations coordinator'], 'submit': ['operations coordinator'], 'dispatch': ['operations coordinator'], 'close': ['operations coordinator'], 'archive': ['operations coordinator']}}

def handle_archive(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = ACTION_RULE.get("transitions_to")
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
