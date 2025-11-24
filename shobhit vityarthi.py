#cafe bill calculator

#define the menu of restaurant 
menu = {
    'Pizza':180,
    'Pasta':160,
    'Burger':100,
    'Coffee':90,
    'salad':80,
    'french fries':70,
    'choclate shake':90,
    'sandwich':110,
}

#greet
print("WELCOME TO XYZ CAFE")
print("Pizza: Rs180\nPasta: Rs160\nBurger: Rs100\nCoffee: Rs90\nsalad: Rs80\nfrench fries: Rs70\nchoclate shake: Rs90\nsandwhich: Rs110 ")

order_total = 0


item_1 = input("enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1}  has been added to your order")

else:
    print("ordered item {item_1} is not avilable yet!")

another_order = input("do you want to add another item? (yes/no) ")
if another_order == "yes":
    item_2 = input("enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print(f"ordered item {item_2} is not available!")
print(f"the total amount of items to pay is {order_total} ")