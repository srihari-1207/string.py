s=input()
s+='#'
count=1
i,j=0,0
while j<len(s):
    if s[i]!=s[j]:
        print(f'{s[i]}{count}',end='')
        count=1
        i=j
    else:
        count+=1
    j+=1