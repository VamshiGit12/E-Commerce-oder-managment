# ============================================================
#   E-Commerce Order Management System
# ============================================================

products = []
orders = []
customers = set()


# ── helpers ──────────────────────────────────────────────────

def _find_product_by_id(pid):
    """Return the product dict whose 'id' matches pid, or None."""
    for p in products:
        if p["id"] == pid:
            return p
    return None


def _print_separator():
    print("-" * 40)


# ── 1. Add product ────────────────────────────────────────────

def add_product():
    print("\n[ Add Product ]")
    try:
        pid = int(input("  Product ID   : "))
    except ValueError:
        print("  ✗ Product ID must be a number.")
        return

    if _find_product_by_id(pid):
        print(f"  ✗ A product with ID {pid} already exists.")
        return

    name = input("  Product name : ").strip().lower()
    if not name:
        print("  ✗ Name cannot be empty.")
        return

    try:
        price = float(input("  Price        : "))
        if price < 0:
            raise ValueError
    except ValueError:
        print("  ✗ Price must be a non-negative number.")
        return

    products.append({"id": pid, "name": name, "price": price, "sold": 0})
    print(f"  ✓ '{name}' added successfully.")


# ── 2. View products ──────────────────────────────────────────

def view_products():
    print("\n[ Product List ]")
    if not products:
        print("  No products yet.")
        return
    _print_separator()
    print(f"  {'ID':<6} {'Name':<20} {'Price':>8}  {'Sold':>6}")
    _print_separator()
    for p in products:
        print(f"  {p['id']:<6} {p['name'].title():<20} ${p['price']:>7.2f}  {p['sold']:>6}")
    _print_separator()


# ── 3. Place order ────────────────────────────────────────────

def place_order():
    print("\n[ Place Order ]")
    customer = input("  Customer name: ").strip().lower()
    if not customer:
        print("  ✗ Customer name cannot be empty.")
        return

    try:
        pid = int(input("  Product ID   : "))
    except ValueError:
        print("  ✗ Product ID must be a number.")
        return

    product = _find_product_by_id(pid)
    if not product:
        print(f"  ✗ No product found with ID {pid}.")
        return

    try:
        qty = int(input("  Quantity     : "))
        if qty <= 0:
            raise ValueError
    except ValueError:
        print("  ✗ Quantity must be a positive integer.")
        return

    total = product["price"] * qty
    order = {
        "order_id": len(orders) + 1,
        "customer": customer,
        "product_id": pid,
        "product_name": product["name"],
        "qty": qty,
        "total": total,
    }
    orders.append(order)
    product["sold"] += qty
    customers.add(customer)

    print(f"  ✓ Order #{order['order_id']} placed — "
          f"{qty}× {product['name'].title()} = ${total:.2f}")


# ── 4. View orders ────────────────────────────────────────────

def view_orders():
    print("\n[ All Orders ]")
    if not orders:
        print("  No orders yet.")
        return
    _print_separator()
    print(f"  {'#':<5} {'Customer':<15} {'Product':<18} {'Qty':>4}  {'Total':>8}")
    _print_separator()
    for o in orders:
        print(f"  {o['order_id']:<5} {o['customer'].title():<15} "
              f"{o['product_name'].title():<18} {o['qty']:>4}  ${o['total']:>7.2f}")
    _print_separator()


# ── 5. Total sales ────────────────────────────────────────────

def total_sales():
    print("\n[ Total Sales ]")
    if not orders:
        print("  No orders yet.")
        return
    grand = sum(o["total"] for o in orders)
    print(f"  Orders placed : {len(orders)}")
    print(f"  Unique customers: {len(customers)}")
    print(f"  Grand total   : ${grand:.2f}")


# ── 6. Search product ─────────────────────────────────────────

def search_product():
    print("\n[ Search Product ]")
    query = input("  Enter product name: ").strip().lower()
    results = [p for p in products if query in p["name"]]
    if not results:
        print(f"  ✗ No products matching '{query}'.")
        return
    for p in results:
        print(f"  • ID {p['id']} | {p['name'].title()} | ${p['price']:.2f} | sold: {p['sold']}")


# ── 7. Top-selling product ────────────────────────────────────

def top_selling():
    print("\n[ Top-Selling Product ]")
    sold_products = [p for p in products if p["sold"] > 0]
    if not sold_products:
        print("  No sales recorded yet.")
        return
    best = max(sold_products, key=lambda p: p["sold"])
    print(f"  🏆 {best['name'].title()} — {best['sold']} units sold (${best['price']:.2f} each)")


# ── Menu & main loop ──────────────────────────────────────────

MENU = """
╔══════════════════════════════════╗
║   E-Commerce Order Management   ║
╠══════════════════════════════════╣
║  1. Add product                 ║
║  2. View products               ║
║  3. Place order                 ║
║  4. View all orders             ║
║  5. Total sales                 ║
║  6. Search product              ║
║  7. Top-selling product         ║
║  8. Exit                        ║
╚══════════════════════════════════╝"""

ACTIONS = {
    "1": add_product,
    "2": view_products,
    "3": place_order,
    "4": view_orders,
    "5": total_sales,
    "6": search_product,
    "7": top_selling,
}


def main():
    while True:
        print(MENU)
        choice = input("  Select option (1-8): ").strip()
        if choice == "8":
            print("\n  Goodbye! 👋\n")
            break
        action = ACTIONS.get(choice)
        if action:
            action()
        else:
            print("  ✗ Invalid option. Please enter 1–8.")


if __name__ == "__main__":
    main()