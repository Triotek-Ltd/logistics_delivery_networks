"""Doc runtime hooks for freight_leg_record."""

class DocRuntime:
    doc_key = "freight_leg_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'start', 'complete', 'flag_exception', 'archive']
