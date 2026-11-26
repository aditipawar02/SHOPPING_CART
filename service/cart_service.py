from database.db import Shopping_cart
from models.shopping_cart import create_product


#  1] Add Items/ Products to Cart

def add_customer( cust_id , cust_name , p_name , p_qty ) :
    if cust_id in Shopping_cart :
        return "Product is already exists in cart "
    
        customer == create_product(cust_id , cust_name , p_name , p_qty)
        db[product[id]] = product
    return"Product Added Sucessfully"

# 2] Remove Items/Products from cart

def Remove_product( p_name ) :
    if p_name in Shopping_cart :
        return "Product is Removed from cart "
    
        customer == Remove_product(p_name)
        db[product[id]] = product
    return"Product Removed Sucessfully"

# 3] Calculate Total bill

def calculate_total(cust_id) :
    cart = Shopping_cart[cust_id]['cart']
    total = 0
    for product in cart :
        total = total + ( product['price'] * product['qty'] )
    return total

 # 4] Apply discount if bill > 5000 

# def apply_discount(price) :
#     cart = Shopping_cart
#     discount = 0
#     for product in Shopping_cart :
#         if product['price'] > 5000 :
#             discount = product['price'] * [0.10]
#     print(f"Discount applied: {discount}")
#     return discount
            
  
def apply_discount(price) :
    price = float(price)

    if price > 5000 :
     discount = price * 0.20
    else :
     discount = 0
    
     print(f"Discount Applied : {discount}")
     return discount


# 5] Find most expensive product

def most_expensive_prod(cust_id) :
    
    cart = Shopping_cart[cust_id]['cart']
    expensive = max(cart, key=lambda x : x['price'])
    return expensive


# 6] Display all products from cart

def display_cart(cust_id) :
    print(f"\nCart of {Shopping_cart[cust_id]['name']}:")
    for item in Shopping_cart[cust_id]["cart"]:
     print(f"{item['product']} - Price: {item['price']} - qty: {item['qty']}")

