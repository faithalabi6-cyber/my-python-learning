menu = {
    "biscuit": 1.69,
    "popcorn":1.99,
    "ice cream": 2.67,
    "soda": 1.68,
    "pizza": 4.59
}


cart = []
total = 0


print("-------------------------")
for key, value in menu.items():
    print(f"{key}: ${value: .2f}")
print("-------------------------")


while True:
    items = input("Enter the item you want to add to your cart (q to quit):").lower()
    if items == "q":
       ans = input("Are you sure you want to quit?: ").lower()
       a = 'yes'
       b = 'no'
       while ans != a and ans != b:
           print('Kindly enter yes or no')
           ans = input("Are you sure you want to quit?: ").lower()
    if ans == a:
        print('Okay, have a nice day!')
        break
    elif items in menu:
        cart.append(items)
        print(f"{items} added to cart.")
        total.append(menu['items'])
