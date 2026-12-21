n = int(input())
temp = n
count = 0
sum = 0
while temp > 0:
    count += 1
    temp //= 10
temp = n
while temp > 0:
    digit = temp % 10
    sum += digit ** count
    temp //= 10
if sum == n:
    print("Armstrong")
else:
    print("Not Armstrong")