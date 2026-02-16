from app.db import get_connection


def save_link(code: str, original_url: str):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO links (code, original_url) VALUES (?, ?)",
            (code, original_url)
        )


def get_link(code: str) -> str | None:
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT original_url FROM links WHERE code = ?",
            (code,)
        )
        row = cur.fetchone()
        return row[0] if row else None
