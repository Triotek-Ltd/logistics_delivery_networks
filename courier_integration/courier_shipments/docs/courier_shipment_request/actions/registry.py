"""Action registry seed for courier_shipment_request."""

from __future__ import annotations


DOC_ID = "courier_shipment_request"
ALLOWED_ACTIONS = ['create', 'submit', 'book', 'dispatch', 'fail', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': 'submitted'}, 'book': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': None}, 'dispatch': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': None}, 'fail': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': None}, 'archive': {'allowed_in_states': ['draft', 'submitted', 'booked', 'dispatched', 'completed', 'failed'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
