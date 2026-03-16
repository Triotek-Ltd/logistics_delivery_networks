"""Action handler seed for delivery_exception_case:investigate."""

from __future__ import annotations


DOC_ID = "delivery_exception_case"
ACTION_ID = "investigate"
ACTION_RULE = {'allowed_in_states': ['opened', 'investigating', 'resolved', 'escalated'], 'transitions_to': None}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['tracking_record', 'tracking_checkpoint', 'shipment_record', 'marketplace_return_case'], 'borrowed_fields': ['shipment/tracking status from linked docs'], 'inferred_roles': ['operations coordinator', 'case owner']}, 'actors': ['operations coordinator', 'case owner'], 'action_actors': {'create': ['operations coordinator'], 'assign': ['operations coordinator'], 'close': ['case owner'], 'archive': ['case owner']}}

def handle_investigate(payload: dict, context: dict | None = None) -> dict:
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
