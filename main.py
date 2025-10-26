from food_item import FoodItem
from menu import Menu
from users import Admin, Customer, Employee
from restaurent import Restaurent
from orders import Order

mamar_restaurent = Restaurent("Mamar Restaurent")

def customer_menu():
    name = input("Enter you name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone: ")
    address = input("Enter your address: ")
    customer = Customer(name=name, email=email, phone=phone, address=address)

    while True:
        print(f"Welcome {customer.name}!")
        print("1. View Menu")
        print("2. Add item to cart")
        print("3. View Cart")
        print("4. Pay Bill")
        print("5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            customer.view_menu(mamar_restaurent)
        elif choice == 2:
            item_name = input("Enter item Name: ")
            item_quantity = int(input("Enter item Quantity: "))
            customer.add_to_cart(mamar_restaurent, item_name , item_quantity)
        elif choice == 3:
            customer.view_cart()
        elif choice == 4:
            customer.pay_bill()
        elif choice == 5:
            break
        else:
            print("Invalid choice! Please try again.")




def admin_menu():
    name = input("Enter you name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone: ")
    address = input("Enter your address: ")
    admin = Admin(name=name, email=email, phone=phone, address=address)

    while True:
        print(f"Welcome {admin.name}!")
        print("1. Add New Item to Menu")
        print("2. Add New Employee")
        print("3. View Employees")
        print("4. view Items")
        print("5. Delete Item")
        print("6. Exit")


        choice = int(input("Enter your choice: "))
        if choice == 1:
            item_name = input("Enter item Name: ")
            item_price = int(input("Enter item Price: "))
            item_quantity = int(input("Enter item Quantity: "))
            item = FoodItem(item_name, item_price, item_quantity)
            admin.add_new_item(mamar_restaurent, item)

        elif choice == 2:
            name = input("Enter Employee name: ")
            phone = input("Enter Employee phone: ")
            email = input("Enter Employee email: ")
            address = input("Enter Employee address: ")
            designation = input("Enter Employee designation: ")
            age = int(input("Enter Employee age: "))
            salary = float(input("Enter Employee salary: "))
            employee = Employee(name,email,phone, address,age,designation,salary)
            admin.add_employee(mamar_restaurent, employee)

        elif choice == 3:
            admin.view_employe(mamar_restaurent)
        elif choice == 4:
            admin.view_items(mamar_restaurent)
        elif choice == 5:
            item_name = input("Enter item Name: ")
            admin.remove_item(mamar_restaurent, item_name)
        elif choice == 6:
            break
        else:
            print("Invalid choice! Please try again.")

while True:
    print("Welcome !!")
    print("1. Customer")
    print("2. Admin")
    print("3. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        customer_menu()
    elif choice == 2:
        admin_menu()
    elif choice == 3:
        break
    else:
        print("Invalid choice! Please try again.")