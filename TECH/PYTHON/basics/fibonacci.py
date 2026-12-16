n = int(input())
def fib():
    a = 0
    b = 1
    if n == 1:
        print(a)
    elif n > 1:
        print(a)
        print(b)
        for i in range(n-2):
            temp = a + b
            print(temp)
            a = b
            b = temp
    else:
        print("Invalid")
fib()