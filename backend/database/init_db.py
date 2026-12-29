import sqlite3
import os

# Get the parent directory (app root) to store the database there
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'flower.db')

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# PRODUCTS TABLE
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    old_price INTEGER,
    image TEXT
)
""")

# CONTACT TABLE
cur.execute("""
CREATE TABLE IF NOT EXISTS contact (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    number TEXT,
    message TEXT
)
""")

# CART TABLE
cur.execute("""
CREATE TABLE IF NOT EXISTS cart (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    name TEXT,
    price INTEGER,
    image TEXT
)
""")

# SAMPLE PRODUCTS
products = [
    ('Rose Bouquet', 170, 180, 'img-1.jpg'),
    ('Tulip Arrangement', 130, 150, 'img-2.jpg'),
    ('Sunflower Joy', 140, 150, 'img-3.jpg'),
    ('Lily Collection', 160, 170, 'img-4.jpg'),
    ('Daisy Dreams', 120, 140, 'img-5.jpg'),
    ('Cherry Blossoms', 180, 200, 'img-6.png'),
    ('Violet Beauty', 150, 160, 'img-7.jpg'),
    ('Orchid Elegance', 190, 210, 'img-8.jpg'),
    ('Lavender Calm', 110, 120, 'img-9.jpg'),
    ('Peony Paradise', 200, 220, 'img-10.png'),
    ('Hibiscus Bloom', 140, 160, 'img-11.png'),
    ('Jasmine Garden', 150, 180, 'img-12.png'),
]

for name, price, old_price, image in products:
    cur.execute("""
    INSERT INTO products (name, price, old_price, image)
    VALUES (?, ?, ?, ?)
    """, (name, price, old_price, image))

conn.commit()
conn.close()

print("Database created successfully!")

