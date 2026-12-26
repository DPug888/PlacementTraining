str = "This is python programming"
print("python" in str)

print(str[2:12])

print(str[::-1])

rev = ""
for i in range(len(str)-1, -1, -1):
    rev = rev+str[i]
print(rev)

strr = input(""" """)
print(strr)