from product import Product
from database import get_connection
from cart import Cart
from orders import Order


class Customer:

    def __init__(self):
        self.customer_id = None
        self.name = ""
        self.email = ""
        self.phone = ""
        self.address = ""

    def register_customer(self):

        print("\n========== CUSTOMER REGISTRATION ==========")

        self.name = input("Enter your name: ")
        self.email = input("Enter your email: ")
        self.phone = input("Enter your phone number: ")
        self.address = input("Enter your address: ")

        if self.name == "" or self.email == "":
            print("\nName and email cannot be empty!")
            return

        if "@" not in self.email or "." not in self.email:
            print("\nPlease enter a valid email address!")
            return

        if self.phone != "" and not self.phone.isdigit():
            print("\nPhone number must contain only digits!")
            return

        connection = get_connection()

        if connection is None:
            print("Unable to register. Database connection failed.")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                INSERT INTO customers
                (name, email, phone, address)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                self.name,
                self.email,
                self.phone,
                self.address
            )

            cursor.execute(query, values)

            connection.commit()

            self.customer_id = cursor.lastrowid

            print("\nCustomer registered successfully!")
            print("Your Customer ID is:", self.customer_id)

        except Exception as error:
            print("\nRegistration failed:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


#LOGIN CUSTOMER


    def login_customer(self):

        print("\n========== CUSTOMER IDENTIFICATION ==========")

        email = input("Enter your registered email: ")

        if email == "":
            print("Email cannot be empty!")
            return False

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return False

        cursor = None

        try:

            cursor = connection.cursor()

            query = "SELECT * FROM customers WHERE email = %s"

            cursor.execute(query, (email,))

            customer = cursor.fetchone()

            if customer is not None:

                self.customer_id = customer[0]
                self.name = customer[1]
                self.email = customer[2]
                self.phone = customer[3]
                self.address = customer[4]

                print("\nWelcome,", self.name)
                print("Customer ID:", self.customer_id)

                return True

            else:

                print("\nCustomer not found! Please register first.")
                return False

        except Exception as error:

            print("Error:", error)
            return False

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()



#CUSTOMER MENU



   
    def customer_menu(self):

        cart = Cart()
        product = Product()
        order = Order()

        while True:

            print("\n========== CUSTOMER MENU ==========")
            print("1. View Products")
            print("2. Search Products")
            print("3. Add Product to Cart")
            print("4. View Cart")
            print("5. Remove Product from Cart")
            print("6. Place Order")
            print("7. View Order History")
            print("8. Logout")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                product.view_products()

            elif choice == "2":
                product.search_products()

            elif choice == "3":
                cart.add_to_cart()

            elif choice == "4":
                cart.view_cart()

            elif choice == "5":
                cart.remove_from_cart()

            elif choice == "6":
                order.place_order(self.customer_id, cart)

            elif choice == "7":
                order.view_order_history(self.customer_id)

            elif choice == "8":
                cart.items.clear()
                print("\nLogged out successfully!")
                break

            else:
                print("\nInvalid choice! Please enter 1 to 8.")
