def test_create_and_list_users(client):
    r = client.post("/api/v1/users", json={"name": "Ayrton", "email": "ayrton@f1.com"})
    assert r.status_code == 201, r.text
    assert r.json()["id"] == 1

    r = client.get("/api/v1/users")
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_duplicate_email_returns_400(client):
    client.post("/api/v1/users", json={"name": "A", "email": "a@f1.com"})
    r = client.post("/api/v1/users", json={"name": "B", "email": "a@f1.com"})
    assert r.status_code == 400
