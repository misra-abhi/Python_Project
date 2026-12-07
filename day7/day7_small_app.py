
# ============================================================
# DAY 7: INVENTORY, ORDER AND CUSTOMER MANAGEMENT SYSTEM
# ============================================================


# ------------------------------------------------------------
# 1. PRODUCT DATABASE
# ------------------------------------------------------------

inventory = {
    "PR101": {
        "name": "Laptop",
        "price": 55000,
        "stock": 10,
        "category": "Electronics"
    },
    "PR102": {
        "name": "Mouse",
        "price": 500,
        "stock": 50,
        "category": "Accessories"
    },
    "PR103": {
        "name": "Keyboard",
        "price": 1200,
        "stock": 30,
        "category": "Accessories"
    },
    "PR104": {
        "name": "Monitor",
        "price": 12000,
        "stock": 15,
        "category": "Electronics"
    },
    "PR105": {
        "name": "USB Cable",
        "price": 200,
        "stock": 20,
        "category": "Accessories"
    }
}


# ------------------------------------------------------------
# 2. CUSTOMER DATABASE
# ------------------------------------------------------------

customer_details = {}


# ------------------------------------------------------------
# 3. ORDER DATABASE
# ------------------------------------------------------------

order_history = []

next_order_id = 1001


# ------------------------------------------------------------
# 4. FIND PRODUCT
# ------------------------------------------------------------

def find_product(product_code: str) -> dict | None:

    product_code = product_code.strip().upper()

    return inventory.get(product_code)


# ------------------------------------------------------------
# 5. ADD CUSTOMER
# ------------------------------------------------------------

def add_customer(customer_id: str, name: str, phone: str) -> bool:

    customer_id = customer_id.strip().upper()

    if customer_id in customer_details:
        return False

    customer_details[customer_id] = {
        "name": name,
        "phone": phone
    }

    return True


# ------------------------------------------------------------
# 6. FIND CUSTOMER
# ------------------------------------------------------------

def find_customer(customer_id: str) -> dict | None:

    customer_id = customer_id.strip().upper()

    return customer_details.get(customer_id)


# ------------------------------------------------------------
# 7. DISPLAY PRODUCTS
# ------------------------------------------------------------

def display_products() -> None:

    if not inventory:
        print("No products available!")
        return

    print("\n" + "=" * 75)
    print("PRODUCT INVENTORY")
    print("=" * 75)

    print(f"{'Code':<12}{'Name':<18}{'Price':<12}{'Stock':<10}{'Category'}")

    print("-" * 75)

    for code, product in inventory.items():

        print(
            f"{code:<12}"
            f"{product['name']:<18}"
            f"{product['price']:<12}"
            f"{product['stock']:<10}"
            f"{product['category']}"
        )

    print("=" * 75)


# ------------------------------------------------------------
# 8. DISPLAY CUSTOMERS
# ------------------------------------------------------------

def display_customers() -> None:

    if not customer_details:
        print("No customers registered!")
        return

    print("\n" + "=" * 60)
    print("CUSTOMER DETAILS")
    print("=" * 60)

    for customer_id, customer in customer_details.items():

        print(f"Customer ID   : {customer_id}")
        print(f"Customer Name : {customer['name']}")
        print(f"Phone Number  : {customer['phone']}")
        print("-" * 60)


# ------------------------------------------------------------
# 9. SEARCH PRODUCT
# ------------------------------------------------------------

def search_product() -> None:

    code = input("Enter Product Code: ")

    product = find_product(code)

    if product is None:
        print("Product not found!")
        return

    print("\nProduct Details")
    print("Name     :", product["name"])
    print("Price    :", product["price"])
    print("Stock    :", product["stock"])
    print("Category :", product["category"])


# ------------------------------------------------------------
# 10. SEARCH CUSTOMER
# ------------------------------------------------------------

def search_customer() -> None:

    customer_id = input("Enter Customer ID: ")

    customer = find_customer(customer_id)

    if customer is None:
        print("Customer not found!")
        return

    print("\nCustomer Details")
    print("Customer ID   :", customer_id.upper())
    print("Customer Name :", customer["name"])
    print("Phone Number  :", customer["phone"])


# ------------------------------------------------------------
# 11. CALCULATE TOTAL
# ------------------------------------------------------------

def calculate_total(
    price: float,
    quantity: int,
    discount: float = 0
) -> float:

    subtotal = price * quantity

    discount_amount = subtotal * discount / 100

    final_total = subtotal - discount_amount

    return final_total


# ------------------------------------------------------------
# 12. ADD PRODUCT
# ------------------------------------------------------------

def add_product(
    product_code: str,
    name: str,
    price: float,
    stock: int,
    category: str = "General"
) -> bool:

    product_code = product_code.strip().upper()

    if product_code in inventory:
        return False

    inventory[product_code] = {
        "name": name,
        "price": price,
        "stock": stock,
        "category": category
    }

    return True


# ------------------------------------------------------------
# 13. UPDATE PRODUCT
# ------------------------------------------------------------

def update_product(
    product_code: str,
    name: str,
    price: float,
    category: str
) -> bool:

    product = find_product(product_code)

    if product is None:
        return False

    product["name"] = name
    product["price"] = price
    product["category"] = category

    return True


# ------------------------------------------------------------
# 14. CHECK QUANTITY
# ------------------------------------------------------------

def check_quantity(product: dict, quantity: int) -> bool:

    if quantity <= 0:
        return False

    if quantity > product["stock"]:
        return False

    return True


# ------------------------------------------------------------
# 15. PLACE ORDER WITH CUSTOMER DETAILS
# ------------------------------------------------------------

def place_order(
    customer_id: str,
    product_code: str,
    quantity: int,
    discount: float = 0
) -> dict | None:

    global next_order_id

    # Find customer

    customer = find_customer(customer_id)

    if customer is None:
        print("Customer not found!")
        return None

    # Find product

    product = find_product(product_code)

    if product is None:
        print("Product not found!")
        return None

    # Check quantity

    if not check_quantity(product, quantity):
        print("Invalid quantity or insufficient stock!")
        return None

    # Validate discount

    if discount < 0 or discount > 100:
        print("Discount must be between 0 and 100!")
        return None

    # Calculate total

    total = calculate_total(
        price=product["price"],
        quantity=quantity,
        discount=discount
    )

    # Create order

    order = {
        "order_id": next_order_id,
        "customer_id": customer_id.strip().upper(),
        "customer_name": customer["name"],
        "phone": customer["phone"],
        "product_code": product_code.strip().upper(),
        "product_name": product["name"],
        "quantity": quantity,
        "discount": discount,
        "total": total,
        "status": "Placed"
    }

    # Update stock

    product["stock"] -= quantity

    # Save order

    order_history.append(order)

    next_order_id += 1

    return order


# ------------------------------------------------------------
# 16. CANCEL ORDER
# ------------------------------------------------------------

def cancel_order(order_id: int) -> bool:

    for order in order_history:

        if order["order_id"] == order_id:

            if order["status"] == "Cancelled":
                return False

            product = find_product(order["product_code"])

            if product is not None:
                product["stock"] += order["quantity"]

            order["status"] = "Cancelled"

            return True

    return False


# ------------------------------------------------------------
# 17. GET ORDER HISTORY
# ------------------------------------------------------------

def get_order_history() -> list:

    return order_history


# ------------------------------------------------------------
# 18. ADD CUSTOMER MENU
# ------------------------------------------------------------

def add_customer_menu() -> None:

    print("\nADD NEW CUSTOMER")

    customer_id = input("Enter Customer ID: ")
    name = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")

    result = add_customer(customer_id, name, phone)

    if result:
        print("Customer added successfully!")
    else:
        print("Customer ID already exists!")


# ------------------------------------------------------------
# 19. ADD PRODUCT MENU
# ------------------------------------------------------------

def add_product_menu() -> None:

    print("\nADD NEW PRODUCT")

    code = input("Enter Product Code: ")
    name = input("Enter Product Name: ")
    price = float(input("Enter Product Price: "))
    stock = int(input("Enter Product Stock: "))
    category = input("Enter Category: ")

    result = add_product(code, name, price, stock, category)

    if result:
        print("Product added successfully!")
    else:
        print("Product Code already exists!")


# ------------------------------------------------------------
# 20. UPDATE PRODUCT MENU
# ------------------------------------------------------------

def update_product_menu() -> None:

    print("\nUPDATE PRODUCT")

    code = input("Enter Product Code: ")
    name = input("Enter New Product Name: ")
    price = float(input("Enter New Price: "))
    category = input("Enter New Category: ")

    result = update_product(
        product_code=code,
        name=name,
        price=price,
        category=category
    )

    if result:
        print("Product updated successfully!")
    else:
        print("Product not found!")


# ------------------------------------------------------------
# 21. ORDER MENU
# ------------------------------------------------------------

def order_menu() -> None:

    print("\nPLACE NEW ORDER")

    customer_id = input("Enter Customer ID: ")

    code = input("Enter Product Code: ")

    quantity = int(input("Enter Quantity: "))

    discount = float(input("Enter Discount (%): "))

    order = place_order(
        customer_id=customer_id,
        product_code=code,
        quantity=quantity,
        discount=discount
    )

    if order is None:
        print("Order could not be placed!")
        return

    print("\n" + "=" * 45)
    print("ORDER RECEIPT")
    print("=" * 45)

    print("Order ID      :", order["order_id"])
    print("Customer ID   :", order["customer_id"])
    print("Customer Name :", order["customer_name"])
    print("Phone Number  :", order["phone"])
    print("Product       :", order["product_name"])
    print("Quantity      :", order["quantity"])
    print("Discount      :", order["discount"], "%")
    print("Total Amount  : ₹", order["total"])
    print("Status        :", order["status"])

    print("=" * 45)


# ------------------------------------------------------------
# 22. ORDER HISTORY MENU
# ------------------------------------------------------------

def order_history_menu() -> None:

    orders = get_order_history()

    if not orders:
        print("No orders found!")
        return

    print("\n" + "=" * 65)
    print("ORDER HISTORY")
    print("=" * 65)

    for order in orders:

        print("Order ID      :", order["order_id"])
        print("Customer Name :", order["customer_name"])
        print("Customer ID   :", order["customer_id"])
        print("Product       :", order["product_name"])
        print("Quantity      :", order["quantity"])
        print("Total         : ₹", order["total"])
        print("Status        :", order["status"])

        print("-" * 65)


# ------------------------------------------------------------
# 23. CANCEL ORDER MENU
# ------------------------------------------------------------

def cancel_order_menu() -> None:

    order_id = int(input("Enter Order ID to Cancel: "))

    result = cancel_order(order_id)

    if result:
        print("Order cancelled successfully!")
        print("Stock has been restored.")
    else:
        print("Order not found or already cancelled!")


# ------------------------------------------------------------
# 24. MAIN MENU
# ------------------------------------------------------------

def main() -> None:

    while True:

        print("\n" + "=" * 50)
        print("INVENTORY, CUSTOMER AND ORDER MANAGEMENT")
        print("=" * 50)

        print("1. Display Products")
        print("2. Search Product")
        print("3. Add Product")
        print("4. Update Product")
        print("5. Add Customer")
        print("6. Display Customers")
        print("7. Search Customer")
        print("8. Place Order")
        print("9. Order History")
        print("10. Cancel Order")
        print("11. Exit")

        print("=" * 50)

        choice = input("Enter Your Choice: ")

        if choice == "1":
            display_products()

        elif choice == "2":
            search_product()

        elif choice == "3":
            add_product_menu()

        elif choice == "4":
            update_product_menu()

        elif choice == "5":
            add_customer_menu()

        elif choice == "6":
            display_customers()

        elif choice == "7":
            search_customer()

        elif choice == "8":
            order_menu()

        elif choice == "9":
            order_history_menu()

        elif choice == "10":
            cancel_order_menu()

        elif choice == "11":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


# ------------------------------------------------------------
# 25. PROGRAM START
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
