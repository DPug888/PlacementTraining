r = int(input())
c = int(input())
t = int(input())
total = r*c
if ((t> r) and (t <=r+r)):
    print("Mango tree")
elif ((t > total-r-r) and (t < total - r)):
    print("Mango tree")
else:
    print("No")