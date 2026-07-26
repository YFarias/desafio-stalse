def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_tickets(client):
    response = client.get("/tickets/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_and_patch_ticket(client):
    created = client.post(
        "/tickets/",
        json={
            "subject": "Login falhou",
            "priority": "high",
            "customer": {
                "name": "Ana",
                "channel_type": "email",
                "channel": "ana@email.com",
            },
        },
    )
    assert created.status_code == 201
    ticket_id = created.json()["id"]
    assert created.json()["status"] == "open"

    patched = client.patch(
        f"/tickets/{ticket_id}",
        json={"status": "in_progress", "priority": "medium"},
    )
    assert patched.status_code == 200
    body = patched.json()
    assert body["status"] == "in_progress"
    assert body["priority"] == "medium"
    assert body["subject"] == "Login falhou"
