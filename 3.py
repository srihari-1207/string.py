#Count Vowels
data=input('enter variable ')
count=0
vowels='aeiouAEIOU'
for i in data:
    if i in vowels:
        count+=1
print(count)

