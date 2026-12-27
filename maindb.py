
import crud_database

while True:

    print("\n========== CUSTOMER MANAGEMENT ==========")
    print("1. Add Customer")
    print("2. Display Customers")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Sorting")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        crud_database.add_customer()

    elif choice == 2:
        crud_database.display_customer()

    elif choice == 3:
        crud_database.update_customer()

    elif choice == 4:
        crud_database.delete_customer()

    elif choice == 5:
        crud_database.cust_sorting()
    elif choice == 6:
         print("Thank you for using Customer Management System!")
         break
    else:
        print("Invalid Choice!")
