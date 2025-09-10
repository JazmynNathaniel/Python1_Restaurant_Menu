print("Welcome To Bob's Burger Joint")
print("Please Select your meal:")
print("1. Burger $5.99")
print("2. Pizza $7.99")
print("3. Salad $4.99")
meal_type = int(input("Enter the number corresponding to your meal: "))
print("You have selected option", meal_type)
if meal_type == 1:  # Burger
    print("You have selected Burger")
    meal_price = 5.99
    print(f"Your meal price is: ${meal_price}")
elif meal_type == 2:  # Pizza
    print("You have selected Pizza")
    meal_price = 7.99
    print(f"Your meal price is: ${meal_price}")
elif meal_type == 3:  # Salad
    print("You have selected Salad")
    meal_price = 4.99
    print(f"Your meal price is: ${meal_price}")
else:
    print("Invalid selection. Please select a valid meal option.")
    meal_price = 0
if meal_price > 0:
    quantity = int(input("Enter the quantity you would like to order: "))
    total_price = meal_price * quantity
    print("Would you like to add a drink for $1.99?")
    print("1. Yes")
    print("2. No")
    drink_option = int(input("Enter 1 for Yes or 2 for No: "))
    if drink_option == 1:
        drink_price = 1.99
        total_price += drink_price * quantity
        print(f"Drink added. Drink price is: ${drink_price} each.")
    print(f"Your total price is: ${total_price:.2f}")
    payment = float(input("Enter your payment amount: $"))
    if payment >= total_price:
        change = payment - total_price
        print(f"Payment accepted. Your change is: ${change:.2f}")
        print("Thank you for dining with us!")
