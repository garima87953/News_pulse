from db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM articles")

count = cursor.fetchone()[0]

print("Total Articles:", count)

conn.close()