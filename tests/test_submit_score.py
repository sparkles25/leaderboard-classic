def test_submit_score(client):
    player_response = client.post("/players", json={"username": "alice"})
    player_id = player_response.json()["id"]

    response = client.post("/scores", json={"player_id": player_id, "value": 125})

    assert response.status_code == 201
    body = response.json()
    assert body["player_id"] == player_id
    assert body["value"] == 125


def test_submit_score_for_missing_player_returns_404(client):
    response = client.post("/scores", json={"player_id": 999, "value": 50})

    assert response.status_code == 404
    assert response.json()["detail"] == "Player not found"
