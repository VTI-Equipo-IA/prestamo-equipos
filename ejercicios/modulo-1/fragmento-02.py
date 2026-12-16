# Fragmento 2. Origen: app/repository.py
import sqlite3

from fastapi import FastAPI, Query

app = FastAPI()


def search_equipment(conn: sqlite3.Connection, term: str) -> list[dict]:
    """Busca equipos cuyo nombre o código contenga el término."""
    rows = conn.execute(
        f"SELECT * FROM equipment WHERE name LIKE '%{term}%' OR code LIKE '%{term}%' "
        "ORDER BY code"
    ).fetchall()
    return [dict(row) for row in rows]


@app.get("/equipment/search")
def search(q: str = Query(min_length=2, max_length=50)):
    conn = sqlite3.connect("prestamos.db")
    conn.row_factory = sqlite3.Row
    try:
        return search_equipment(conn, q)
    finally:
        conn.close()
