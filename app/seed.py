"""Carga datos de ejemplo. Uso: uv run python -m app.seed"""

from app.db import connect

EQUIPMENT = [
    ("NB-001", "Notebook Lenovo ThinkPad", "notebook"),
    ("NB-002", "Notebook Dell Latitude", "notebook"),
    ("PR-001", "Proyector Epson", "proyector"),
    ("CA-001", "Cámara Canon EOS", "camara"),
]
BORROWERS = [("Ana Pérez", "ana.perez@example.com"), ("Luis Soto", "luis.soto@example.com")]


def main() -> None:
    conn = connect()
    conn.executemany("INSERT INTO equipment (code, name, category) VALUES (?, ?, ?)", EQUIPMENT)
    conn.executemany("INSERT INTO borrowers (name, email) VALUES (?, ?)", BORROWERS)
    conn.commit()
    print("Datos de ejemplo cargados.")


if __name__ == "__main__":
    main()
