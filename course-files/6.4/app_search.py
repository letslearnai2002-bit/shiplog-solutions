

@app.get("/api/projects/{slug}/search")
def search_entries(slug: str, q: str, conn: sqlite3.Connection = Conn) -> list[Entry]:
    return _call(repo.search_entries, conn, slug, q)
