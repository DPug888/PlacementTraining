r = int(input())
c = int(input())
a = []
b = []
res = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    a.append(row)
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    b.append(row)
for i in range(r):
    row = []
    for j in range(c):
        row.append(a[i][j] + b[i][j])
    res.append(row)
print(res)