from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# 初始化数据库
def init_db():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            sku TEXT,
            stock INTEGER,
            price REAL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        sku = request.form["sku"]
        stock = request.form["stock"]
        price = request.form["price"]

        cursor.execute(
            "INSERT INTO products (name, sku, stock, price) VALUES (?, ?, ?, ?)",
            (name, sku, stock, price)
        )
        conn.commit()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    conn.close()

    return render_template("index.html", products=products)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
