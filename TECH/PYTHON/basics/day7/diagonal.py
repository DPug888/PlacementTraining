n = int(input())
for i in range(0,n):
    for j in range(0,n):
        if (i == j):
            print("#" , end = " ")
        elif(i+j == n-1):
            print("#" , end = " ")
        elif (i == 0 or j ==0 or i == n-1 or j == n-1):
            print("*" , end = " ")
        else:
            print(" ", end = " ")
    print()