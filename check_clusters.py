from db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM clusters"
)

count = cursor.fetchone()[0]

print("Clusters:", count)

conn.close()