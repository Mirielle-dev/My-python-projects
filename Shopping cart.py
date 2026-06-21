#Shopping cart program

foods= []
prices= []
total_price= 0

#While loop to permanently break the program if the user wants to quit

while True:
    food = input("Enter a food to buy (q to quit):")
    if food =="q":
        break
    else:
        price= float(input( f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)
#Decoration like it is shown on the receipt

print("-------------------HERE'S YOUR CART------------------")

for food in foods:
    print(food," ")

for price in prices:
    total_price += price
print("-------------------END OF YOUR CART-------------------")
print("-----------TOTAL---------------------")

print(f' Your total is: ${total_price}')



