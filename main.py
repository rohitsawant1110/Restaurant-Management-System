from restaurant import (
    add_food,
    view_menu,
    update_food,
    delete_food,
    register_customer,
    view_customers,
    place_order,
    generate_bill,
    daily_sales_report,
    view_orders
    
)

# MAIN MENU

def main():

    while True:

        print("\n====================================")
        print("       RESTAURANT MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Food Item")
        print("2. View Food Menu")
        print("3. Update Food Price")
        print("4. Delete Food Item")
        print("5. Customer Registration")
        print("6. View Customers")
        print("7. Place Customer Order")
        print("8. Generate Bill")
        print("9. Daily Sales Report")
        print("10. View All Orders")
        print("11. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_food()

        elif choice == "2":
            view_menu()

        elif choice == "3":
            update_food()

        elif choice == "4":
            delete_food()

        elif choice == "5":
            register_customer()

        elif choice == "6":
            view_customers()

        elif choice == "7":
            place_order()

        elif choice == "8":
            generate_bill()

        elif choice == "9":
            daily_sales_report()

        elif choice == "10":
            view_orders()

        elif choice == "11":
            print("Thank you for using Restaurant Management System!")
            break

        else:
            print("Invalid choice! Please try again.")

# RUN APPLICATION

if __name__ == "__main__":
    main()
