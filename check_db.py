import sqlite3

conn = sqlite3.connect('flower.db')
cur = conn.cursor()
rows = cur.execute('SELECT id, name, image FROM products ORDER BY id').fetchall()
print(f"Total products: {len(rows)}\n")
for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Image: {row[2]}")
conn.close()
