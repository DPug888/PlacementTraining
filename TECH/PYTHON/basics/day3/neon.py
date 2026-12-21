n = int(input())
square = n * n
sum = 0

while square > 0:
    digit = square % 10
    sum += digit
    square //= 10

if sum == n:
    print("Neon")
else:
    print("Not Neon")