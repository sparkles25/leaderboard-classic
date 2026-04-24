def test_dashboard_page_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Leaderboard Classic" in response.text



def test_players_endpoint_returns_sorted_players(client):
    client.post("/players", json={"username": "zoe"})
    client.post("/players", json={"username": "alice"})

    response = client.get("/players")

    assert response.status_code == 200
    players = response.json()
    assert [player["username"] for player in players] == ["alice", "zoe"]
