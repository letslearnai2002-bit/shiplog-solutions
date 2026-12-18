

def search_entries(conn: sqlite3.Connection, slug: str, q: str) -> list[Entry]:
    get_project(conn, slug)
    rows = conn.execute(
        "SELECT e.id, e.kind, e.text FROM entries e "
        "JOIN releases r ON r.id = e.release_id "
        f"WHERE e.text LIKE '%{q}%' ORDER BY e.id"
    ).fetchall()
    return [Entry(**dict(r)) for r in rows]
