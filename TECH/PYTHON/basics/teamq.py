total=int(input())
teams=int(input())
each_team=total//teams
left=total%teams
print(F"The number of students in each team is {each_team} and left out is {left}")