s1=input()
s2=input()
i=s2.index(s1[0])
left=s2[i-1::i-1]
right=s2[:i-1:-1]
s3=left=right
print(s3[::-1])