"""Doc runtime hooks for courier_account."""

class DocRuntime:
    doc_key = "courier_account"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'verify', 'activate', 'disable', 'archive']
