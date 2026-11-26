shopping_cart = {
    "cust_101" : {
        "name" : "Aditi" , 
        "cart" : [
            {"product" : "Laptop" , "price" : 50000 , "Quantity" : 1} ,
            {"product" : "Mouse" , "price" : 500 , "Quantity" : 2}

        ]
    } ,
    "cust_102" : {
        "name" : "Sejal" ,
        "cart" : [
            {"product" : "Tv" , "price" : 40000 , "Quantity" : 1}

        ]
    },

    "cust_103" : {
        "name" : "Tejal" ,
        "cart" : [
            {"product" : "Mobile" , "price" : 40000 , "Quantity" : 1}

        ]
    }
}

from database.db import Shopping_cart


# 1] Add Items/ Products to Cart

def add_product_cart():
    cust_id = input("Enter Your Customer Id :")
    print("Enter Product Details For Add to Cart")
    name = input("Enter Product Name :")
    price = float(input("Enter Product Price :"))
    qty = int(input("Enter Product qty :"))

    product = {"product" : name , "price" : price , "qty" : qty}

    if cust_id in Shopping_cart :
        Shopping_cart[cust_id]['cart'].append(product)

    # 2] Remove Items/Products from cart

def remove_product_cart():
    cust_id = input("Enter Your Customer Id :")
    print("Enter Product Details For Add to Cart")
    name = input("Enter Product Name :")
    price = float(input("Enter Product Price :"))
    qty = int(input("Enter Product qty :"))

    product = {"product" : name , "price" : price , "qty" : qty}

    if cust_id in Shopping_cart :
     Shopping_cart[cust_id]['cart'].remove(product)


     # 3] Calculate Total bill

     

