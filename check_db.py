import sqlite3

conn = sqlite3.connect("careerpilot.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM history")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
