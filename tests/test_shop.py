"""Normal behaviour. These tests pass while the shop is vulnerable and must still pass once it is fixed."""
from types import SimpleNamespace

import requests

from shop import sessions, users, webhooks


def test_find_product(client):
    assert client.get("/products?name=lamp").get_json() == [{"name": "lamp", "price": 30}]
    assert client.get("/products?name=sofa").get_json() == []


def test_hello(client):
    reply = client.get("/hello?name=Asha")
    assert reply.status_code == 200 and "Hello Asha" in reply.text


def test_report(client):
    assert client.get("/report?name=january.txt").text.strip() == "January sales: 120"
    assert client.get("/report?name=missing.txt").status_code == 404


def test_log_search(client):
    assert client.get("/log-search?word=paid").get_json() == ["order 1 paid", "order 2 paid"]
    assert client.get("/log-search?word=nothing").get_json() == []


def test_partner_status(client, monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, **options: SimpleNamespace(text="up", status_code=200))
    assert client.get("/partner-status?site=partner.example.com").text == "up"
    assert client.get("/partner-status").status_code == 400


def test_notify(monkeypatch):
    sent = []
    monkeypatch.setattr(requests, "post", lambda url, **options: sent.append(options["json"]) or SimpleNamespace(status_code=202))
    assert webhooks.notify({"id": 1}) == 202 and sent == [{"id": 1}]


def test_basket_round_trip(client):
    saved = sessions.save_basket({"lamp": 2})
    assert sessions.load_basket(saved) == {"lamp": 2}
    client.set_cookie("basket", saved)
    assert client.get("/basket").get_json() == {"lamp": 2}


def test_import(client):
    assert client.post("/import", data="- name: lamp\n- name: desk\n").get_json() == {"count": 2}


def test_total(client):
    assert client.get("/total?numbers=[1,2,3]").get_json() == {"total": 6}
    assert client.get("/total?numbers=[1,").status_code == 400


def test_password():
    stored = users.hash_password("correct horse")
    assert users.check_password("correct horse", stored) and not users.check_password("wrong", stored)
