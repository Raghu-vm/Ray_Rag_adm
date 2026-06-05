from typing import Any, Dict, List


async def list_documents(pool) -> List[Dict[str, Any]]:
    rows = await pool.fetch("SELECT * FROM public.admin_metadata;")
    return [dict(row) for row in rows]


async def get_file_contents(pool, file_id: str) -> str:
    try:
        row = await pool.fetchrow(
            """
            SELECT string_agg(text, ' ') as document_text
            FROM admin_pg
            WHERE metadata->>'file_id' = $1
            GROUP BY metadata->>'file_id';
            """,
            file_id,
        )
    except Exception:
        row = await pool.fetchrow(
            """
            SELECT string_agg(content, ' ') as document_text
            FROM admin_pg
            WHERE metadata->>'file_id' = $1
            GROUP BY metadata->>'file_id';
            """,
            file_id,
        )
    if not row:
        return ""
    return row["document_text"] or ""
