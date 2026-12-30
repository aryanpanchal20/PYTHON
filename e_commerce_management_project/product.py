
from database import get_connection


class Product:

    def view_products(self):

        print("\n========== AVAILABLE PRODUCTS ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                SELECT products.product_id,
                    products.product_name,
                    categories.category_name,
                    products.price,
                    products.stock,
                    products.description
                FROM products
                LEFT JOIN categories
                ON products.category_id = categories.category_id
            """

            cursor.execute(query)

            products = cursor.fetchall()

            if len(products) == 0:
                print("\nNo products available currently.")
                return

            print("\nID | Product | Category | Price | Stock")
            print("------------------------------------------")

            for product in products:

                print(
                    product[0], "|",
                    product[1], "|",
                    product[2], "|",
                    product[3], "|",
                    product[4]
                )

        except Exception as error:
            print("Unable to display products:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def search_products(self):

        print("\n========== SEARCH PRODUCTS ==========")

        product_name = input("Enter product name to search: ")

        if product_name == "":
            print("Product name cannot be empty!")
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
                WHERE product_name LIKE %s
            """

            cursor.execute(query, ("%" + product_name + "%",))

            products = cursor.fetchall()

            if len(products) == 0:
                print("\nNo matching products found.")
                return

            print("\nMatching Products:")

            for product in products:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Price:", product[2])
                print("Available Stock:", product[3])

        except Exception as error:
            print("Search failed:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()
