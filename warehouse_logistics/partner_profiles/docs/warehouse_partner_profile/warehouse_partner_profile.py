"""Doc runtime hooks for warehouse_partner_profile."""

class DocRuntime:
    doc_key = "warehouse_partner_profile"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'verify', 'activate', 'disable', 'archive']
