"""Doc runtime hooks for freight_status_event."""

class DocRuntime:
    doc_key = "freight_status_event"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
