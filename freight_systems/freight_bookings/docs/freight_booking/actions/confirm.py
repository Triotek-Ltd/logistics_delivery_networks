"""Action handler seed for freight_booking:confirm."""

from __future__ import annotations


DOC_ID = "freight_booking"
ACTION_ID = "confirm"
ACTION_RULE = {'allowed_in_states': ['draft', 'submitted', 'confirmed', 'in_transit', 'completed', 'cancelled'], 'transitions_to': 'confirmed'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['freight_leg_record', 'freight_status_event', 'transport_booking', 'customs_declaration_record'], 'borrowed_fields': ['transport or shipment context from operations logistics docs'], 'inferred_roles': ['operations coordinator']}, 'actors': ['operations coordinator'], 'action_actors': {'create': ['operations coordinator'], 'submit': ['operations coordinator'], 'confirm': ['operations coordinator'], 'dispatch': ['operations coordinator'], 'cancel': ['operations coordinator'], 'archive': ['operations coordinator']}}

def handle_confirm(payload: dict, context: dict | None = None) -> dict:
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
