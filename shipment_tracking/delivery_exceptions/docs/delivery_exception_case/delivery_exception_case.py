"""Doc runtime hooks for delivery_exception_case."""

class DocRuntime:
    doc_key = "delivery_exception_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'investigate', 'resolve', 'escalate', 'close', 'archive']
