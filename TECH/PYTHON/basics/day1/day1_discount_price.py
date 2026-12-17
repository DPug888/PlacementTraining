item1 = float(input("Enter the price of I1:"))
item2 = float(input("Enter the price of I2:"))
d = int(input("Enter the discount value:"))
total = item1+item2
paid = total*(d/100)
discounted = total - paid
print(f"{total:.2f}")
print(f"{paid:.2f}")
print(f"{discounted:.2f}")