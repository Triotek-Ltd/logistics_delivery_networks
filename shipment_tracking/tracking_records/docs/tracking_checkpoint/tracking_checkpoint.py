"""Doc runtime hooks for tracking_checkpoint."""

class DocRuntime:
    doc_key = "tracking_checkpoint"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'archive']
