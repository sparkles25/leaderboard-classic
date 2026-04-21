def test_global_leaderboard_orders_players_by_total_score(client):
    alice = client.post("/players", json={"username": "alice"}).json()
    bob = client.post("/players", json={"username": "bob"}).json()

    client.post("/scores", json={"player_id": alice["id"], "value": 50})
    client.post("/scores", json={"player_id": bob["id"], "value": 100})
    client.post("/scores", json={"player_id": alice["id"], "value": 75})

    response = client.get("/leaderboard")

    assert response.status_code == 200
    entries = response.json()["entries"]
    assert entries[0]["username"] == "alice"
    assert entries[0]["total_score"] == 125
    assert entries[0]["rank"] == 1
    assert entries[1]["username"] == "bob"
    assert entries[1]["total_score"] == 100
