# Find All Permutations
from itertools import permutations
s = "abc"
perms = [''.join(p) for p in permutations(s)]
print(perms)