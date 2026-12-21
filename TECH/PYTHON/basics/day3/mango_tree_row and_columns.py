r = int(input())
c = int(input())
t = int(input())
total = r*c
if (t > total-r):
    print("Mango tree")
elif (t%r==2):
    print("Mango tree")
else:
    print("No")

# r = int(input())
# c = int(input())
# t = int(input())
# total = r*c
# if (t%r==1 or t%r==0):
#     print("Mango tree")
# else:
#     print("No")