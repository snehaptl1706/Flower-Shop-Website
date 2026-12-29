from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import re

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static",
)

DATABASE = "flower.db"

# ---------- DATABASE CONNECTION ----------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def validate_payment_details(payment_method, payment_details):
    payment_details = payment_details.strip()
    if not payment_details:
        return False
    if payment_method == "Credit / Debit Card":
        return bool(re.fullmatch(r"\d{12,19}", payment_details))
    if payment_method == "UPI":
        return bool(re.fullmatch(r"[A-Za-z0-9._\-]{3,}@[A-Za-z]{2,}", payment_details))
    if payment_method == "Net Banking":
        return len(payment_details) >= 5
    if payment_method == "Wallet":
        return len(payment_details) >= 5
    return False


# ---------- CREATE TABLES IF NOT EXISTS ----------
def create_tables():
    conn = get_db_connection()
    cur = conn.cursor()

    # Products Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price INTEGER NOT NULL,
            old_price INTEGER,
            image TEXT NOT NULL
        )
    """)

    # Cart Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            name TEXT,
            price INTEGER,
            image TEXT
        )
    """)

    # Contact Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contact (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            number TEXT,
            message TEXT
        )
    """)

    # Favorites Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            name TEXT,
            price INTEGER,
            image TEXT
        )
    """)

    # User Profile Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_profile (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            city TEXT,
            zip_code TEXT
        )
    """)

    # Seed sample products if the products table is empty
    cur.execute("SELECT COUNT(*) FROM products")
    if cur.fetchone()[0] == 0:
        sample_products = [
            ("Rose Bouquet", 170, 180, "img-1.jpg"),
            ("Tulip Arrangement", 130, 150, "img-2.jpg"),
            ("Sunflower Joy", 140, 150, "img-3.jpg"),
            ("Lily Collection", 160, 170, "img-4.jpg"),
            ("Daisy Dreams", 120, 140, "img-5.jpg"),
            ("Cherry Blossoms", 180, 200, "img-6.png"),
            ("Violet Beauty", 150, 160, "img-7.jpg"),
            ("Orchid Elegance", 190, 210, "img-8.jpg"),
            ("Lavender Calm", 110, 120, "img-9.jpg"),
            ("Peony Paradise", 200, 220, "img-10.png"),
            ("Hibiscus Bloom", 140, 160, "img-11.png"),
            ("Jasmine Garden", 150, 180, "img-12.png"),
        ]
        cur.executemany(
            "INSERT INTO products (name, price, old_price, image) VALUES (?, ?, ?, ?)",
            sample_products,
        )

    conn.commit()
    conn.close()


# ---------- HOME PAGE ----------
@app.route("/")
def home():
    conn = get_db_connection()
    products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()
    return render_template("index.html", products=products)


# ---------- ADD TO CART ----------
@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?", (id,)
    ).fetchone()

    if product:
        conn.execute(
            "INSERT INTO cart (product_id, name, price, image) VALUES (?, ?, ?, ?)",
            (product["id"], product["name"], product["price"], product["image"])
        )
        conn.commit()

    conn.close()
    return redirect(url_for("cart"))


# ---------- CART PAGE ----------
@app.route("/cart")
def cart():
    conn = get_db_connection()
    cart_items = conn.execute("SELECT * FROM cart").fetchall()
    conn.close()
    total_price = sum(item["price"] for item in cart_items)
    return render_template("cart.html", cart_items=cart_items, total_price=total_price)


# ---------- CHECKOUT / PAYMENT ----------
@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    conn = get_db_connection()
    cart_items = conn.execute("SELECT * FROM cart").fetchall()
    total_price = sum(item["price"] for item in cart_items)

    if request.method == "POST":
        payment_method = request.form.get("payment_method", "")
        if payment_method and cart_items:
            conn.close()
            return render_template("payment_form.html", payment_method=payment_method, total_price=total_price)

    conn.close()
    return render_template("checkout.html", cart_items=cart_items, total_price=total_price)


# ---------- PAYMENT CONFIRMATION ----------
@app.route("/payment", methods=["GET", "POST"])
def payment():
    if request.method == "GET":
        return redirect(url_for("checkout"))

    conn = get_db_connection()
    cart_items = conn.execute("SELECT * FROM cart").fetchall()
    total_price = sum(item["price"] for item in cart_items)

    payment_method = request.form.get("payment_method", "")
    payment_details = request.form.get("payment_details", "").strip()

    if not payment_method or not payment_details or not cart_items:
        error = "Please select a payment method and enter valid payment details."
        conn.close()
        return render_template("payment_form.html", payment_method=payment_method, total_price=total_price, error=error)

    conn.execute("DELETE FROM cart")
    conn.commit()
    conn.close()
    return render_template("payment_success.html", payment_method=payment_method, total_price=total_price)


# ---------- REMOVE FROM CART ----------
@app.route("/remove/<int:id>")
def remove(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM cart WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("cart"))


# ---------- CONTACT FORM ----------
@app.route("/contact", methods=["POST"])
def contact():
    name = request.form["name"]
    email = request.form["email"]
    number = request.form["number"]
    message = request.form["message"]

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO contact (name, email, number, message) VALUES (?, ?, ?, ?)",
        (name, email, number, message)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# ---------- ADD TO FAVORITES ----------
@app.route("/add_to_favorites/<int:id>")
def add_to_favorites(id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?", (id,)
    ).fetchone()

    if product:
        # Check if product already in favorites
        existing = conn.execute(
            "SELECT * FROM favorites WHERE product_id = ?", (id,)
        ).fetchone()
        
        if not existing:
            conn.execute(
                "INSERT INTO favorites (product_id, name, price, image) VALUES (?, ?, ?, ?)",
                (product["id"], product["name"], product["price"], product["image"])
            )
            conn.commit()

    conn.close()
    return redirect(url_for("home"))


# ---------- FAVORITES PAGE ----------
@app.route("/favorites")
def favorites():
    conn = get_db_connection()
    favorites_items = conn.execute("SELECT * FROM favorites").fetchall()
    conn.close()
    return render_template("favorites.html", favorites_items=favorites_items)


# ---------- REMOVE FROM FAVORITES ----------
@app.route("/remove_favorite/<int:id>")
def remove_favorite(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM favorites WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("favorites"))


# ---------- PROFILE PAGE ----------
@app.route("/profile")
def profile():
    conn = get_db_connection()
    profile = conn.execute("SELECT * FROM user_profile LIMIT 1").fetchone()
    conn.close()
    return render_template("profile.html", profile=profile)


# ---------- UPDATE PROFILE ----------
@app.route("/update_profile", methods=["POST"])
def update_profile():
    name = request.form.get("name", "")
    email = request.form.get("email", "")
    phone = request.form.get("phone", "")
    address = request.form.get("address", "")
    city = request.form.get("city", "")
    zip_code = request.form.get("zip_code", "")

    conn = get_db_connection()
    existing = conn.execute("SELECT * FROM user_profile LIMIT 1").fetchone()
    
    if existing:
        conn.execute("""
            UPDATE user_profile 
            SET name = ?, email = ?, phone = ?, address = ?, city = ?, zip_code = ?
            WHERE id = ?
        """, (name, email, phone, address, city, zip_code, existing["id"]))
    else:
        conn.execute("""
            INSERT INTO user_profile (name, email, phone, address, city, zip_code)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, email, phone, address, city, zip_code))
    
    conn.commit()
    conn.close()
    return redirect(url_for("profile"))


# ---------- RUN APP ----------
create_tables()   # auto create tables on start

if __name__ == "__main__":
    app.run(debug=True)
