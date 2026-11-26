from service.cart_service import add_customer
from service.cart_service import calculate_total
from service.cart_service import apply_discount
from service.cart_service import most_expensive_prod
from service.cart_service import display_cart


def menu() : 
    print("***************** Welcome To Shopping Cart ******************")
    print("1] Add items to cart")
    print("2] Remove items")
    print("3] Calculate total bill")
    print("4] Apply discount if bill > 5000 ")
    print("5] Find most expensive product")
    print("6] Display all products from cart")
    print("7] Exit cart")
    

def user_input_handler() :
    while( True ):
        menu()
        user_choice = int(input("Enter Your Choice :"))

        if user_choice == 1 :
            cust_id = int(input("cust_id :"))
            p_name = input("Enter Product Name :")
            p_price = float(input("Enter Product Price :"))
            p_qty = int(input("Enter Product qty :"))
            message = ("Add_product")
            print(message)



        elif user_choice == 2 :
            pass

        elif user_choice == 3 : 
            total = calculate_total(input("Enter cust_id :"))
            print(total)

        elif user_choice == 4 :
            total = apply_discount(input("Enter p_price : "))
            print(total)

        elif user_choice == 5 :
            total = most_expensive_prod(input("Enter cust_id :"))
            print(total)

        elif user_choice == 6 :
            total = display_cart(input("Enter cust_id :"))
            print(total)

        elif user_choice == 7 :
            break