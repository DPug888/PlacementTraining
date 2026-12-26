num = int(input())
def neon(n):
    square = n*n
    sum = 0
    while square > 0:
        digit = square % 10
        sum = sum + digit
        square = square // 10
    if sum == n:
        print("Neon Number")
    else:
        print("Not a Neon Number")
neon(num)