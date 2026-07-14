import sqlite3


def create_database():
    conn = sqlite3.connect("support.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT,
            query TEXT,
            agent TEXT,
            response TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_ticket(ticket_id, query, agent, response):
    conn = sqlite3.connect("support.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tickets (ticket_id, query, agent, response)
        VALUES (?, ?, ?, ?)
        """,
        (ticket_id, query, agent, response)
    )

    conn.commit()
    conn.close()


def get_ticket_counts():
    conn = sqlite3.connect("support.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tickets")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tickets WHERE agent = ?", ("Billing",))
    billing = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tickets WHERE agent = ?", ("Technical",))
    technical = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tickets WHERE agent = ?", ("Escalation",))
    escalation = cursor.fetchone()[0]

    conn.close()

    return {
        "total": total,
        "billing": billing,
        "technical": technical,
        "escalation": escalation
    }