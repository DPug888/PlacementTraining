n = int(input())
lis = []
for i in range(n):
    lis.append(int(input()))
print(lis)
print(lis[0])
print(lis[-1])
lis.append(45)
print(max(lis))
