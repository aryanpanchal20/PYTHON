
from database import get_connection


class Reports:

    def total_sales(self):

        print("\n========== TOTAL SALES REPORT ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                SELECT SUM(total_amount)
                FROM orders
            """

            cursor.execute(query)

            result = cursor.fetchone()

            total = result[0]

            if total is None:
                total = 0

            print("\nTotal Sales: ₹", total)

        except Exception as error:
            print("Unable to generate sales report:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def order_report(self):

        print("\n========== ORDER REPORT ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                SELECT orders.order_id,
                       customers.name,
                       orders.order_date,
                       orders.total_amount,
                       orders.order_status
                FROM orders
                JOIN customers
                ON orders.customer_id = customers.customer_id
                ORDER BY orders.order_id DESC
            """

            cursor.execute(query)

            orders = cursor.fetchall()

            if len(orders) == 0:
                print("\nNo orders found.")
                return

            for order in orders:

                print("\nOrder ID:", order[0])
                print("Customer Name:", order[1])
                print("Order Date:", order[2])
                print("Total Amount: ₹", order[3])
                print("Status:", order[4])

        except Exception as error:
            print("Unable to generate order report:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def product_report(self):

        print("\n========== PRODUCT STOCK REPORT ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                SELECT product_id, product_name, price, stock
                FROM products
            """

            cursor.execute(query)

            products = cursor.fetchall()

            if len(products) == 0:
                print("\nNo products found.")
                return

            for product in products:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Price: ₹", product[2])
                print("Available Stock:", product[3])

        except Exception as error:
            print("Unable to generate product report:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()
