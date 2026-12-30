
from database import get_connection


class Cart:

    def __init__(self):
        self.items = []

    def add_to_cart(self):

        print("\n========== ADD PRODUCT TO CART ==========")

        product_id = input("Enter Product ID: ")
        quantity = input("Enter Quantity: ")

        try:

            product_id = int(product_id)
            quantity = int(quantity)

            if product_id <= 0 or quantity <= 0:
                print("\nProduct ID and quantity must be greater than zero!")
                return

        except ValueError:
            print("\nPlease enter valid numbers!")
            return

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
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))

            product = cursor.fetchone()

            if product is None:
                print("\nProduct not found!")
                return

            if quantity > product[3]:
                print("\nNot enough stock available!")
                print("Available stock:", product[3])
                return

            for item in self.items:

                if item["product_id"] == product_id:

                    if item["quantity"] + quantity > product[3]:
                        print("\nRequested quantity exceeds available stock!")
                        return

                    item["quantity"] += quantity

                    print("\nProduct quantity updated in cart!")
                    return

            cart_item = {
                "product_id": product[0],
                "product_name": product[1],
                "price": float(product[2]),
                "quantity": quantity
            }

            self.items.append(cart_item)

            print("\nProduct added to cart successfully!")

        except Exception as error:
            print("\nUnable to add product:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def view_cart(self):

        print("\n========== YOUR SHOPPING CART ==========")

        if len(self.items) == 0:
            print("\nYour cart is empty!")
            return

        total = 0

        print("\nID | Product | Price | Quantity | Subtotal")
        print("--------------------------------------------")

        for item in self.items:

            subtotal = item["price"] * item["quantity"]

            total = total + subtotal

            print(
                item["product_id"], "|",
                item["product_name"], "|",
                item["price"], "|",
                item["quantity"], "|",
                subtotal
            )

        print("--------------------------------------------")
        print("Total Amount: ₹", total)


    def remove_from_cart(self):

        print("\n========== REMOVE PRODUCT FROM CART ==========")

        if len(self.items) == 0:
            print("\nYour cart is empty!")
            return

        product_id = input("Enter Product ID to remove: ")

        try:
            product_id = int(product_id)

            if product_id <= 0:
                print("Invalid Product ID!")
                return

        except ValueError:
            print("Please enter a valid Product ID!")
            return

        for item in self.items:

            if item["product_id"] == product_id:

                self.items.remove(item)

                print("\nProduct removed from cart!")
                return

        print("\nProduct not found in your cart!")
