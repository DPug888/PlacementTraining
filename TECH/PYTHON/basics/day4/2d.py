r = int(input())
c = int(input())
l = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    l.append(row)
print(l)