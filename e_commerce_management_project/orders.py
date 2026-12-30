
from database import get_connection


class Order:

    def place_order(self, customer_id, cart):

        print("\n========== PLACE ORDER ==========")

        if len(cart.items) == 0:
            print("\nYour cart is empty!")
            return

        total_amount = 0

        for item in cart.items:
            total_amount = total_amount + (item["price"] * item["quantity"])

        print("\nOrder Summary:")

        for item in cart.items:

            subtotal = item["price"] * item["quantity"]

            print(
                item["product_name"],
                "x", item["quantity"],
                "= ₹", subtotal
            )

        print("\nTotal Amount: ₹", total_amount)

        choice = input("\nConfirm order? (yes/no): ")

        if choice.lower() != "yes":
            print("\nOrder cancelled.")
            return

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            # CHECK PRODUCT STOCK

            for item in cart.items:

                query = """
                    SELECT stock FROM products
                    WHERE product_id = %s
                """

                cursor.execute(query, (item["product_id"],))

                product = cursor.fetchone()

                if product is None or product[0] < item["quantity"]:

                    print("\nInsufficient stock for:", item["product_name"])
                    print("Order cannot be placed.")
                    connection.rollback()
                    return

            # INSERT ORDER

            query = """
                INSERT INTO orders
                (customer_id, total_amount, order_status)
                VALUES (%s, %s, %s)
            """

            cursor.execute(query, (customer_id, total_amount, "Pending"))

            order_id = cursor.lastrowid

            # INSERT ORDER ITEMS AND UPDATE STOCK

            for item in cart.items:

                query = """
                    INSERT INTO order_items
                    (order_id, product_id, quantity, price)
                    VALUES (%s, %s, %s, %s)
                """

                values = (
                    order_id,
                    item["product_id"],
                    item["quantity"],
                    item["price"]
                )

                cursor.execute(query, values)

                query = """
                    UPDATE products
                    SET stock = stock - %s
                    WHERE product_id = %s
                """

                cursor.execute(
                    query,
                    (item["quantity"], item["product_id"])
                )

            # INSERT PAYMENT DETAILS

            query = """
                INSERT INTO payments
                (order_id, payment_method, payment_amount, payment_status)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (order_id, "Cash on Delivery", total_amount, "Pending")
            )

            connection.commit()

            print("\nOrder placed successfully!")
            print("Order ID:", order_id)
            print("Total Amount: ₹", total_amount)
            print("Payment Method: Cash on Delivery")
            print("Payment Status: Pending")

            cart.items.clear()

        except Exception as error:

            connection.rollback()
            print("\nUnable to place order:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def view_order_history(self, customer_id):

        print("\n========== ORDER HISTORY ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                SELECT order_id, order_date, total_amount, order_status
                FROM orders
                WHERE customer_id = %s
                ORDER BY order_date DESC
            """

            cursor.execute(query, (customer_id,))

            orders = cursor.fetchall()

            if len(orders) == 0:
                print("\nYou have not placed any orders yet.")
                return

            for order in orders:

                print("\nOrder ID:", order[0])
                print("Order Date:", order[1])
                print("Total Amount: ₹", order[2])
                print("Order Status:", order[3])

        except Exception as error:

            print("Unable to display order history:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()
