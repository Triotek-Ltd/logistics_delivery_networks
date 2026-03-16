"""Action handler seed for partner_inventory_snapshot:archive."""

from __future__ import annotations


DOC_ID = "partner_inventory_snapshot"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['active'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['warehouse_partner_profile', 'external_fulfillment_order', 'inventory_balance'], 'borrowed_fields': ['partner identity from warehouse_partner_profile', 'item refs from internal inventory where linked'], 'inferred_roles': ['account owner', 'operations coordinator']}, 'actors': ['account owner', 'operations coordinator'], 'action_actors': {'record': ['account owner'], 'review': ['operations coordinator'], 'archive': ['account owner']}}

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
