# Check if two strings are anagrams
s1='listen'
s2='silent'
n1=sorted(s1.lower())
n2=sorted(s2.lower())
if n1==n2:
    print('True')
else:
    print('False')

