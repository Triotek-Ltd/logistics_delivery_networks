"""Action handler seed for warehouse_partner_profile:archive."""

from __future__ import annotations


DOC_ID = "warehouse_partner_profile"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['draft', 'verified', 'active'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['external_fulfillment_order', 'partner_inventory_snapshot'], 'borrowed_fields': ['partner/site context from ecosystem supplier/vendor docs where linked'], 'inferred_roles': ['procurement officer', 'account owner', 'operations coordinator']}, 'actors': ['procurement officer', 'account owner', 'operations coordinator'], 'action_actors': {'create': ['procurement officer'], 'verify': ['operations coordinator'], 'activate': ['account owner'], 'archive': ['account owner']}}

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
