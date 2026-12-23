import requests
from flask import Blueprint, abort, request

bp = Blueprint("webhooks", __name__)
# The only pages the shop needs to reach.
STATUS_PAGES = {
    "partner.example.com": "https://partner.example.com/status",
    "delivery.example.com": "https://delivery.example.com/status",
}


@bp.get("/partner-status")
def partner_status():
    """Fetch a partner's status page. Any site that is not in STATUS_PAGES must give 400."""
    site = request.args.get("site", "")
    if site not in STATUS_PAGES:
        abort(400)
    url = STATUS_PAGES[site]
    response = requests.get(url, timeout=5)
    return response.text, 200, {"Content-Type": "text/plain"}


def notify(order):
    """Tell the delivery partner about an order."""
    return requests.post("https://delivery.example.com/orders", json=order, timeout=5, verify=True).status_code
