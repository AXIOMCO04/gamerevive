"""Stub handlers. Endpoints are added as the protocol is documented
from your own captured traffic (see PROTOCOL.md)."""


def register(router):
    @router.route("GET", "/health")
    def health(req):
        return 200, {"status": "ok"}
