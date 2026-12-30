
from customer import Customer
from admin import Admin 
from reports import Reports

def main_menu():

    while True:

        print("\n================================")
        print("   E-COMMERCE MANAGEMENT SYSTEM")
        print("================================")
        print("1. Customer Section")
        print("2. Admin Section")
        print("3. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            customer = Customer()

            while True:

                print("\n========== CUSTOMER SECTION ==========")
                print("1. Register")
                print("2. Login")
                print("3. Back to Main Menu")

                customer_choice = input("\nEnter your choice: ")

                if customer_choice == "1":
                    customer.register_customer()

                elif customer_choice == "2":

                    if customer.login_customer():
                        customer.customer_menu()

                elif customer_choice == "3":
                    break

                else:
                    print("\nInvalid choice! Please try again.")

        
        elif choice == "2":

            admin = Admin()
            reports = Reports()

            while True:

                print("\n========== ADMIN MENU ==========")
                print("1. Add Category")
                print("2. View Categories")
                print("3. Add Product")
                print("4. View Products")
                print("5. Update Product")
                print("6. Delete Product")
                print("7. Total Sales Report")
                print("8. Order Report")
                print("9. Product Stock Report")
                print("10. Back to Main Menu")

                admin_choice = input("\nEnter your choice: ")

                if admin_choice == "1":
                    admin.add_category()

                elif admin_choice == "2":
                    admin.view_categories()

                elif admin_choice == "3":
                    admin.add_product()

                elif admin_choice == "4":
                    admin.view_products()

                elif admin_choice == "5":
                    admin.update_product()

                elif admin_choice == "6":
                    admin.delete_product()

                elif admin_choice == "7":
                    reports.total_sales()

                elif admin_choice == "8":
                    reports.order_report()

                elif admin_choice == "9":
                    reports.product_report()

                elif admin_choice == "10":
                   break

                else:
                    print("\nInvalid choice! Please enter 1 to 10.")


        elif choice == "3":
            print("\nThank you for using our application!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


main_menu()
