from flask import Flask, render_template, request, redirect, url_for, flash, session
import os

app = Flask(__name__)
app.secret_key = "sparkle_and_shine_secret_key"

# Product list (in-memory list of dictionaries, exactly like console app)
products = [
    {"id": 1, "name": "Gold Necklace",    "price": 25000, "stock": 5},
    {"id": 2, "name": "Diamond Ring",     "price": 45000, "stock": 3},
    {"id": 3, "name": "Silver Bracelet",  "price": 3000,  "stock": 10},
    {"id": 4, "name": "Pearl Earrings",   "price": 5500,  "stock": 8},
    {"id": 5, "name": "Gemstone Pendant", "price": 12000, "stock": 6},
    {"id": 6, "name": "Rose Gold Bangle", "price": 18000, "stock": 4},
]


def find_product(product_id):
    """Helper function to find a product by ID in the in-memory products list."""
    for p in products:
        if p["id"] == product_id:
            return p
    return None


def get_cart_count():
    """Helper function to compute total items in session cart for navbar badge."""
    cart = session.get("cart", [])
    return sum(item["qty"] for item in cart)


# 1. View Products (Home Page)
@app.route("/")
def index():
    if "cart" not in session:
        session["cart"] = []
    return render_template("index.html", products=products, cart_count=get_cart_count())


# 2. Add to Cart
@app.route("/add_to_cart", methods=["POST"])
def add_to_cart_route():
    try:
        product_id = int(request.form.get("product_id", 0))
        qty = int(request.form.get("quantity", 1))
    except (ValueError, TypeError):
        flash("Please enter a valid number.", "error")
        return redirect(url_for("index"))

    product = find_product(product_id)
    if not product:
        flash("Invalid Product ID!", "error")
        return redirect(url_for("index"))

    if qty <= 0:
        flash("Quantity must be greater than 0!", "error")
        return redirect(url_for("index"))

    if qty > product["stock"]:
        flash(f"Only {product['stock']} unit(s) available in stock!", "error")
        return redirect(url_for("index"))

    # Session cart stored as list of dicts
    cart = session.get("cart", [])

    # Check if item already exists in cart, update quantity
    item_found = False
    for item in cart:
        if item["id"] == product_id:
            item["qty"] += qty
            item_found = True
            break

    if not item_found:
        cart.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "qty": qty
        })

    # Reduce in-memory stock
    product["stock"] -= qty

    # Update Flask session
    session["cart"] = cart
    session.modified = True

    flash(f"{product['name']} added to cart!", "success")
    return redirect(url_for("index"))


# 3. View Cart
@app.route("/cart")
def view_cart_route():
    cart = session.get("cart", [])
    total = sum(item["price"] * item["qty"] for item in cart)
    return render_template("cart.html", cart=cart, total=total, cart_count=get_cart_count())


# 4. Remove from Cart
@app.route("/remove_from_cart", methods=["POST"])
def remove_from_cart_route():
    try:
        product_id = int(request.form.get("product_id", 0))
    except (ValueError, TypeError):
        flash("Please enter a valid number.", "error")
        return redirect(url_for("view_cart_route"))

    cart = session.get("cart", [])
    item_to_remove = None

    for item in cart:
        if item["id"] == product_id:
            item_to_remove = item
            break

    if item_to_remove:
        # Restore stock to in-memory list
        product = find_product(product_id)
        if product:
            product["stock"] += item_to_remove["qty"]

        cart.remove(item_to_remove)
        session["cart"] = cart
        session.modified = True
        flash("Item removed from cart!", "success")
    else:
        flash("Item not found in cart!", "error")

    return redirect(url_for("view_cart_route"))


# 5. Checkout
@app.route("/checkout", methods=["GET", "POST"])
def checkout_route():
    cart = session.get("cart", [])
    if not cart:
        flash("Your cart is empty. Add items before checkout.", "error")
        return redirect(url_for("index"))

    total = sum(item["price"] * item["qty"] for item in cart)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()

        if not name or not address:
            flash("Please provide both name and delivery address.", "error")
            return redirect(url_for("checkout_route"))

        # Save order to text file (orders.txt) in the exact format as console app
        try:
            with open("orders.txt", "a") as file:
                file.write("----- New Order -----\n")
                file.write(f"Customer: {name}\n")
                file.write(f"Address: {address}\n")
                for item in cart:
                    file.write(f"{item['name']} x {item['qty']} = Rs.{item['price'] * item['qty']}\n")
                file.write(f"Total: Rs.{total}\n")
                file.write("----------------------\n\n")
        except Exception:
            flash("Could not save order to file, but order is confirmed.", "error")

        # Clear cart session after checkout
        session["cart"] = []
        session.modified = True

        flash(f"Thank you, {name}! Your order of Rs.{total} has been placed. It will be delivered to: {address}", "success")
        return redirect(url_for("index"))

    return render_template("checkout.html", cart=cart, total=total, cart_count=get_cart_count())


# 6. View Order History
@app.route("/order_history")
def view_order_history_route():
    history_content = ""
    if os.path.exists("orders.txt"):
        try:
            with open("orders.txt", "r") as file:
                history_content = file.read()
        except Exception:
            history_content = "Error reading order history."
    else:
        history_content = "No previous orders found."

    return render_template("order_history.html", history_content=history_content, cart_count=get_cart_count())


if __name__ == "__main__":
    app.run(debug=True, port=5000)