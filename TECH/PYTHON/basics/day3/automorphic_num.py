num = int(input())
square = num*num
temp = square
while num > 0:
    digit = num%10
    digit2 = temp%10
    if digit != digit2:
        print("NO")
        break
    num = num // 10
    temp = temp // 10
else:
    print("YES")