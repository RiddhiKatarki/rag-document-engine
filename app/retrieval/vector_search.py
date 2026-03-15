from app.db.connection import get_connection

def search(query_embedding, k=3):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT content
        FROM documents
        ORDER BY embedding <-> %s::vector
        LIMIT %s;
        """,
        (query_embedding, k)
    )

    return [r[0] for r in cursor.fetchall()]