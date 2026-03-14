"""Doc runtime hooks for courier_tracking_event."""

class DocRuntime:
    doc_key = "courier_tracking_event"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
