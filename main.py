
# Store shopping items and their prices
prices = []
items = []

# Welcome message
print("Welcome to Items Shopping")

# Ask the user how many items they want to buy
num = int(input("How many items do you want? "))

if num > 0:
    print("Let's go!")

    # Get the name and price of each item
    for i in range(num):
        name = input(f"What is the name of item number {i+1}? ")
        items.append(name)

        item_price = float(input(f"How much is the {name}?\n$"))
        prices.append(item_price)

    # Ask whether the user wants to see the shopping items
    see_items = input("Do you want to see your items? (yes or no): ").lower()

    if see_items == "yes":
        print(f"Your items are: {items}")
    else:
        input("Press Enter to exit")

    # Ask whether the user wants to see the total price
    see_total = input("Do you want to see the sum of your items? (yes or no): ").lower()

    if see_total == "yes":
        print(f"The total is ${sum(prices)}")
    else:
        input("Press Enter to exit")

else:
    print("Okay, maybe next day!")
  
