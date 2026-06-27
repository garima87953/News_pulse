import sqlite3

DB_NAME = "news.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS articles(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        link TEXT UNIQUE,
        source TEXT,
        summary TEXT,
        content TEXT,
        published TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cluster_articles(
    cluster_id INTEGER,
    article_id INTEGER,
    FOREIGN KEY(cluster_id) REFERENCES clusters(id),
    FOREIGN KEY(article_id) REFERENCES articles(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cluster_articles(
        cluster_id INTEGER,
        article_id INTEGER,
        FOREIGN KEY(cluster_id) REFERENCES clusters(id),
        FOREIGN KEY(article_id) REFERENCES articles(id)
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Database Created Successfully")