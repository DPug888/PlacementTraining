num1 = int(input())
num2 = int(input())

def add1(x, y):
    print(x+y)
add1(num1, num2)

def add2(x, y):
    return x+y
print(add2(num1, num2))

def add3():
    print(num1+num2)
add3()

def add4():
    return num1+num2
print(add4())