birth_year=int(input())
current_year = int(input())
if birth_year < current_year:
    age = current_year - birth_year
else:
    age = (100 - birth_year) + current_year
print(age)