"""Doc runtime hooks for external_fulfillment_order."""

class DocRuntime:
    doc_key = "external_fulfillment_order"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'transmit', 'accept', 'fulfill', 'flag_exception', 'close', 'archive']
