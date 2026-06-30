
#Extract Numbers from String
data="I have 2 apples and 5 oranges"
for i in data:
    if i.isdecimal():
        print(i,end="")