str = input()
num = "1234567890"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower = "abcdefghijklmnopqrstuvwxyz"
spl = "!@#$%^&*()_+><?:.,;-=`~"
valid = False
for i in range(len(str)):
    if (str[i] in num) or (str[i] in upper) or (str[i] in lower):
        valid = True
    else:
        valid = False
if valid == False:
    for char in str:
        if char in str not in num:
            print("NO NUMBERS - ADD ATLEAST ONE NUMBER")
        if char in str not in upper:
            print("NO UPPERCASE - ADD ATLEAST ONE UPPERCASE LETTER")
        if char in str not in lower:
            print("NO LOWERCASE - ADD ATLEAST ONE UPPERCASE LETTER")
        if char in str not in spl:
            print("NO SPECIAL CHARACTER - ADD ATLEAST ONE SPECIAL CHARACTER")
    print("Invalid Password")
else:
    print("Valid Password")
    