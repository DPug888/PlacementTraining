pairs = int(input())
dict1 = {}
for i in range(pairs):
    value_count = int(input())
    value1 = {}
    for k in range(value_count):
        key = input()
        value = input()
        value1.update({key : value})
    dict1.update({i:value1})
print(dict1)