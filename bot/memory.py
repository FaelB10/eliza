"""
Mémoire conversationnelle — stocke l'historique des sessions dans SQLite.
Chaque utilisateur Discord a son propre historique, limité à MAX_HISTORY messages.
"""

import aiosqlite
from bot.config import MAX_HISTORY

DB_PATH = "eliza.db"


async def init_db():
    """Crée la table de mémoire si elle n'existe pas."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_message(user_id: str, role: str, content: str):
    """Enregistre un message (user ou assistant) dans l'historique."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO conversations (user_id, role, content) VALUES (?, ?, ?)",
            (user_id, role, content)
        )
        await db.commit()


async def get_history(user_id: str) -> list[dict]:
    """Récupère les derniers messages de l'utilisateur pour le contexte LLM."""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            """SELECT role, content FROM conversations
               WHERE user_id = ?
               ORDER BY timestamp DESC
               LIMIT ?""",
            (user_id, MAX_HISTORY)
        )
        rows = await cursor.fetchall()

    # Inverser pour avoir l'ordre chronologique
    rows.reverse()
    return [{"role": row[0], "content": row[1]} for row in rows]


async def clear_history(user_id: str):
    """Efface l'historique conversationnel d'un utilisateur (/reset)."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "DELETE FROM conversations WHERE user_id = ?",
            (user_id,)
        )
        await db.commit()
