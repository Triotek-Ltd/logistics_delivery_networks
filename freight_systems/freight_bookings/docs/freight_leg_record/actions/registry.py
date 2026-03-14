"""Action registry seed for freight_leg_record."""

from __future__ import annotations


DOC_ID = "freight_leg_record"
ALLOWED_ACTIONS = ['create', 'start', 'complete', 'flag_exception', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['planned', 'active', 'completed', 'exception'], 'transitions_to': None}, 'start': {'allowed_in_states': ['planned', 'active', 'completed', 'exception'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['planned', 'active', 'completed', 'exception'], 'transitions_to': None}, 'flag_exception': {'allowed_in_states': ['planned', 'active', 'completed', 'exception'], 'transitions_to': None}, 'archive': {'allowed_in_states': ['planned', 'active', 'completed', 'exception'], 'transitions_to': 'archived'}}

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
