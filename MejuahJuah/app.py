import json
import os
import flask

app = flask.Flask(__name__)
app.secret_key = "mejuahjuah"

# =========================
# 🔹 LOAD & SAVE DATA
# =========================
def load_products():
    try:
        with open("products.json", "r") as f:
            return json.load(f)
    except:
        return []

def save_products(data):
    with open("products.json", "w") as f:
        json.dump(data, f, indent=4)

# =========================
# 🔹 HOME
# =========================
@app.route('/')
def home():
    products = load_products()
    return flask.render_template("index.html", products=products)

# =========================
# 🔹 TAMBAH KE KERANJANG
# =========================
@app.route('/add/<int:id>')
def add_to_cart(id):
    if "cart" not in flask.session:
        flask.session["cart"] = []
    flask.session["cart"].append(id)
    return flask.redirect('/')

# =========================
# 🔹 KERANJANG
# =========================
@app.route('/cart')
def cart():
    products = load_products()
    cart_ids = flask.session.get("cart", [])

    cart_items = [p for p in products if p["id"] in cart_ids]
    total = sum(p["price"] for p in cart_items)

    return flask.render_template("cart.html", items=cart_items, total=total)

# =========================
# 🔹 CHECKOUT
# =========================
@app.route('/checkout')
def checkout():
    products = load_products()
    cart_ids = flask.session.get("cart", [])

    cart_items = [p for p in products if p["id"] in cart_ids]
    total = sum(p["price"] for p in cart_items)

    return flask.render_template("checkout.html", items=cart_items, total=total)

# =========================
# 🔹 ADMIN
# =========================
@app.route('/admin', methods=['GET','POST'])
def admin():
    if flask.request.method == 'POST':
        products = load_products()

        name = flask.request.form['name']
        price = int(flask.request.form['price'])
        image = flask.request.form['image']

        new_id = max([p["id"] for p in products], default=0) + 1

        products.append({
            "id": new_id,
            "name": name,
            "price": price,
            "image": image
        })

        save_products(products)

        return flask.redirect('/')

    return flask.render_template("admin.html")

# =========================
# 🔹 RUN
# =========================
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    app.run(debug=True)