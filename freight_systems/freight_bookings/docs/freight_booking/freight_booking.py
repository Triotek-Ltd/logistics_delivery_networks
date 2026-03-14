"""Doc runtime hooks for freight_booking."""

class DocRuntime:
    doc_key = "freight_booking"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'confirm', 'dispatch', 'cancel', 'archive']
