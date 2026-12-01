from database import connect_db
from datetime import date

# ADD FOOD ITEM

def add_food():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    name = input("Enter food name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))

    if price <= 0:
        print("Price must be greater than zero!")
        cur.close()
        conn.close()
        return

    cur.execute("""
        INSERT INTO menu (item_name, category, price)
        VALUES (%s, %s, %s)
    """, (name, category, price))

    conn.commit()

    print("Food item added successfully!")

    cur.close()
    conn.close()

# VIEW FOOD MENU

def view_menu():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM menu
        WHERE availability = TRUE
        ORDER BY item_id
    """)

    records = cur.fetchall()

    print("\n========== FOOD MENU ==========")

    for row in records:
        print("Item ID:", row[0])
        print("Food Name:", row[1])
        print("Category:", row[2])
        print("Price:", row[3])
        print("-----------------------------")

    cur.close()
    conn.close()

# UPDATE FOOD PRICE

def update_food():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    item_id = int(input("Enter food item ID: "))
    price = float(input("Enter new price: "))

    if price <= 0:
        print("Price must be greater than zero!")
        cur.close()
        conn.close()
        return

    cur.execute("""
        UPDATE menu
        SET price = %s
        WHERE item_id = %s
        RETURNING item_id
    """, (price, item_id))

    result = cur.fetchone()

    conn.commit()

    if result:
        print("Food price updated successfully!")
    else:
        print("Food item not found!")

    cur.close()
    conn.close()

# DELETE FOOD ITEM

def delete_food():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    item_id = int(input("Enter food item ID: "))

    cur.execute("""
        UPDATE menu
        SET availability = FALSE
        WHERE item_id = %s
        RETURNING item_id
    """, (item_id,))

    result = cur.fetchone()

    conn.commit()

    if result:
        print("Food item removed from menu!")
    else:
        print("Food item not found!")

    cur.close()
    conn.close()

# CUSTOMER REGISTRATION

def register_customer():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    cur.execute("""
        INSERT INTO customers
        (customer_name, phone, email)
        VALUES (%s, %s, %s)
        RETURNING customer_id
    """, (name, phone, email))

    customer_id = cur.fetchone()[0]

    conn.commit()

    print("Customer registered successfully!")
    print("Customer ID:", customer_id)

    cur.close()
    conn.close()

# VIEW CUSTOMERS

def view_customers():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM customers
        ORDER BY customer_id
    """)

    records = cur.fetchall()

    print("\n========== CUSTOMERS ==========")

    for row in records:
        print(row)

    cur.close()
    conn.close()

# CUSTOMER ORDER

def place_order():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    try:
        customer_id = int(input("Enter customer ID: "))

        cur.execute("""
            SELECT customer_id
            FROM customers
            WHERE customer_id = %s
        """, (customer_id,))

        if not cur.fetchone():
            print("Customer not found!")
            return

        view_menu()

        item_id = int(input("Enter food item ID: "))
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        cur.execute("""
            SELECT price
            FROM menu
            WHERE item_id = %s AND availability = TRUE
        """, (item_id,))

        item = cur.fetchone()

        if not item:
            print("Food item not found!")
            return

        total = item[0] * quantity

        cur.execute("""
            INSERT INTO orders
            (customer_id, item_id, quantity, total_amount)
            VALUES (%s, %s, %s, %s)
            RETURNING order_id
        """, (customer_id, item_id, quantity, total))

        order_id = cur.fetchone()[0]

        conn.commit()

        print("\nOrder placed successfully!")
        print("Order ID:", order_id)
        print("Total Amount:", total)

    except Exception as e:
        conn.rollback()
        print("Order error:", e)

    finally:
        cur.close()
        conn.close()

# GENERATE BILL

def generate_bill():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    try:
        order_id = int(input("Enter order ID: "))

        cur.execute("""
            SELECT o.order_id,
                   c.customer_name,
                   m.item_name,
                   o.quantity,
                   o.total_amount,
                   o.order_date
            FROM orders o
            JOIN customers c
                ON o.customer_id = c.customer_id
            JOIN menu m
                ON o.item_id = m.item_id
            WHERE o.order_id = %s
        """, (order_id,))

        bill = cur.fetchone()

        if not bill:
            print("Order not found!")
            return

        print("\n========== RESTAURANT BILL ==========")
        print("Order ID:", bill[0])
        print("Customer:", bill[1])
        print("Food Item:", bill[2])
        print("Quantity:", bill[3])
        print("Total Amount:", bill[4])
        print("Order Date:", bill[5])
        print("====================================")

        payment_method = input(
            "Enter payment method (Cash/UPI/Card): "
        )

        cur.execute("""
            INSERT INTO payments
            (order_id, amount, payment_method, payment_status)
            VALUES (%s, %s, %s, 'Paid')
            RETURNING payment_id
        """, (order_id, bill[4], payment_method))

        payment_id = cur.fetchone()[0]

        conn.commit()

        print("Payment successful!")
        print("Payment ID:", payment_id)

    except Exception as e:
        conn.rollback()
        print("Billing error:", e)

    finally:
        cur.close()
        conn.close()

# DAILY SALES REPORT

def daily_sales_report():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    cur.execute("""
        SELECT
            DATE(payment_date) AS sales_date,
            COUNT(payment_id) AS total_orders,
            SUM(amount) AS total_sales
        FROM payments
        WHERE payment_status = 'Paid'
          AND DATE(payment_date) = CURRENT_DATE
        GROUP BY DATE(payment_date)
    """)

    report = cur.fetchone()

    print("\n========== DAILY SALES REPORT ==========")

    if report:
        print("Date:", report[0])
        print("Total Payments:", report[1])
        print("Total Sales:", report[2])
    else:
        print("No sales recorded today!")

    cur.close()
    conn.close()

# VIEW ALL ORDERS

def view_orders():
    conn = connect_db()
    if conn is None:
        return

    cur = conn.cursor()

    cur.execute("""
        SELECT o.order_id,
               c.customer_name,
               m.item_name,
               o.quantity,
               o.total_amount,
               o.order_date
        FROM orders o
        JOIN customers c
            ON o.customer_id = c.customer_id
        JOIN menu m
            ON o.item_id = m.item_id
        ORDER BY o.order_id
    """)

    records = cur.fetchall()

    print("\n========== ORDER DETAILS ==========")

    for row in records:
        print(row)

    cur.close()
    conn.close()

