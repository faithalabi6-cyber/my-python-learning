#shopping cart using list

foods = []
prices = []
total = 0

while True:
    food = (input("Enter the food you want to buy (q to quit)): "))
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of the {food}: $ "))
        prices.append(price)
        foods.append(food)

for price in prices:
    total += price

print(f"Your total is: ${total:.2f}")