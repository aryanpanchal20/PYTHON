
from database import get_connection


class Admin:

    def add_category(self):

        print("\n========== ADD CATEGORY ==========")

        category_name = input("Enter category name: ")
        description = input("Enter category description: ")

        if category_name == "":
            print("Category name cannot be empty!")
            return

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                INSERT INTO categories (category_name, description)
                VALUES (%s, %s)
            """

            cursor.execute(query, (category_name, description))
            connection.commit()

            print("\nCategory added successfully!")

        except Exception as error:
            print("\nUnable to add category:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def view_categories(self):

        print("\n========== ALL CATEGORIES ==========")

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            cursor.execute("SELECT * FROM categories")

            categories = cursor.fetchall()

            if len(categories) == 0:
                print("\nNo categories available.")
                return

            for category in categories:

                print("\nCategory ID:", category[0])
                print("Category Name:", category[1])
                print("Description:", category[2])

        except Exception as error:
            print("Unable to display categories:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def add_product(self):

        print("\n========== ADD PRODUCT ==========")

        product_name = input("Enter product name: ")
        price = input("Enter product price: ")
        stock = input("Enter product quantity: ")
        description = input("Enter product description: ")

        if product_name == "" or price == "" or stock == "":
            print("\nProduct name, price and quantity cannot be empty!")
            return

        try:

            price = float(price)
            stock = int(stock)

            if price <= 0 or stock < 0:
                print("\nEnter a valid price and quantity!")
                return

        except ValueError:
            print("\nPrice must be a number and quantity must be a whole number!")
            return

        self.view_categories()

        category_id = input("\nEnter category ID: ")

        try:
            category_id = int(category_id)

            if category_id <= 0:
                print("Invalid category ID!")
                return

        except ValueError:
            print("Category ID must be a number!")
            return

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                INSERT INTO products
                (product_name, category_id, price, stock, description)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                product_name,
                category_id,
                price,
                stock,
                description
            )

            cursor.execute(query, values)
            connection.commit()

            print("\nProduct added successfully!")

        except Exception as error:
            print("\nUnable to add product:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


    def view_products(self):

        print("\n========== ALL PRODUCTS ==========")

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
                       products.stock
                FROM products
                LEFT JOIN categories
                ON products.category_id = categories.category_id
            """

            cursor.execute(query)

            products = cursor.fetchall()

            if len(products) == 0:
                print("\nNo products available.")
                return

            for product in products:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Category:", product[2])
                print("Price:", product[3])
                print("Stock:", product[4])

        except Exception as error:
            print("Unable to display products:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


#update products

    def update_product(self):

        print("\n========== UPDATE PRODUCT ==========")

        product_id = input("Enter Product ID: ")

        try:
            product_id = int(product_id)

            if product_id <= 0:
                print("Invalid Product ID!")
                return

        except ValueError:
            print("Please enter a valid Product ID!")
            return

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM products WHERE product_id = %s",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                print("\nProduct not found!")
                return

            print("\nProduct Name:", product[1])
            print("Current Price:", product[3])
            print("Current Stock:", product[4])

            price = input("\nEnter new price: ")
            stock = input("Enter new stock: ")

            try:
                price = float(price)
                stock = int(stock)

                if price <= 0 or stock < 0:
                    print("Enter a valid price and stock!")
                    return

            except ValueError:
                print("Invalid price or stock!")
                return

            query = """
                UPDATE products
                SET price = %s, stock = %s
                WHERE product_id = %s
            """

            cursor.execute(query, (price, stock, product_id))

            connection.commit()

            print("\nProduct updated successfully!")

        except Exception as error:
            print("Unable to update product:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()


#DELETE PRODUCT



    def delete_product(self):

        print("\n========== DELETE PRODUCT ==========")

        product_id = input("Enter Product ID: ")

        try:
            product_id = int(product_id)

            if product_id <= 0:
                print("Invalid Product ID!")
                return

        except ValueError:
            print("Please enter a valid Product ID!")
            return

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = None

        try:

            cursor = connection.cursor()

            cursor.execute(
                "SELECT product_name FROM products WHERE product_id = %s",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                print("\nProduct not found!")
                return

            print("\nProduct:", product[0])

            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":

                cursor.execute(
                    "DELETE FROM products WHERE product_id = %s",
                    (product_id,)
                )

                connection.commit()

                print("\nProduct deleted successfully!")

            else:
                print("\nDeletion cancelled.")

        except Exception as error:
            print("\nUnable to delete product:", error)

        finally:

            if cursor is not None:
                cursor.close()

            connection.close()



    # LOW STOCK ALERT

    def low_stock_alert(self):

        connection = get_connection()

        if connection is None:
            print("Database connection failed!")
            return

        cursor = connection.cursor()

        try:
            query = """
            SELECT product_id, product_name, stock
            FROM products
            WHERE stock < 5
            """

            cursor.execute(query)
            products = cursor.fetchall()

            print("\n========== LOW STOCK ALERT ==========")

            if len(products) == 0:
                print("All products have sufficient stock.")

            else:
                for product in products:

                    if product[2] == 0:
                        print("OUT OF STOCK:", product[1])

                    else:
                        print("LOW STOCK:", product[1],
                              "| Available:", product[2])

        except Exception as error:
            print("Error:", error)

        finally:
            cursor.close()
            connection.close()
