"""Doc runtime hooks for tracking_record."""

class DocRuntime:
    doc_key = "tracking_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update_status', 'close', 'archive']
