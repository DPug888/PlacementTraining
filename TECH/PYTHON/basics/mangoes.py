x=float(input("Enter the price of a dozen mangoes: "))
y=int(input("Enter the price at which one mango is being sold:"))
price_of_one = x/12
if price_of_one > y:
    loss = (x- (12 * y))
    print(f"Loss: {(x- (12 * y)):.2f}")
elif price_of_one == y:
    print("Same price!")
else:
    profit = (12*y) - x
    print(f"Profit: {profit:.2f}")
    