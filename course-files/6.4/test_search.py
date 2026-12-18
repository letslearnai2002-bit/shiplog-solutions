

def test_search_finds_an_entry(client, project):
    client.post(
        f"/api/projects/{project}/releases", json={"version": "1.0.0", "released_on": "2026-01-10"}
    )
    client.post(
        f"/api/projects/{project}/releases/1.0.0/entries",
        json={"kind": "fixed", "text": "Login works on Safari"},
    )
    r = client.get(f"/api/projects/{project}/search", params={"q": "Safari"})
    assert r.json()[0]["text"] == "Login works on Safari"
