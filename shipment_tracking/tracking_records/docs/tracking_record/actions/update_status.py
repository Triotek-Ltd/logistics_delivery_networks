"""Action handler seed for tracking_record:update_status."""

from __future__ import annotations


DOC_ID = "tracking_record"
ACTION_ID = "update_status"
ACTION_RULE = {'allowed_in_states': ['created', 'in_transit', 'delivered', 'exception'], 'transitions_to': None}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['tracking_checkpoint', 'delivery_exception_case', 'shipment_record', 'courier_tracking_event'], 'borrowed_fields': ['shipment', 'carrier context from linked docs'], 'inferred_roles': ['operations coordinator', 'case owner']}, 'actors': ['operations coordinator', 'case owner'], 'action_actors': {'create': ['operations coordinator'], 'close': ['case owner'], 'archive': ['case owner']}}

def handle_update_status(payload: dict, context: dict | None = None) -> dict:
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
