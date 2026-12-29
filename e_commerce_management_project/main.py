
from customer import Customer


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
            print("\nWelcome to Admin Section!")

        elif choice == "3":
            print("\nThank you for using our application!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


main_menu()
