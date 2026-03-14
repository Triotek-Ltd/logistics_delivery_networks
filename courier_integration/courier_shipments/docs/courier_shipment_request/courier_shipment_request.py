"""Doc runtime hooks for courier_shipment_request."""

class DocRuntime:
    doc_key = "courier_shipment_request"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'book', 'dispatch', 'fail', 'close', 'archive']
