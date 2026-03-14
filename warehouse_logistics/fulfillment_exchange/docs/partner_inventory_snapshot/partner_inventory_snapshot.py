"""Doc runtime hooks for partner_inventory_snapshot."""

class DocRuntime:
    doc_key = "partner_inventory_snapshot"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'archive']
