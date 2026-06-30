# Truncate String
s = "The world is round"
n = 10
if len(s) > n:
    result = s[:n] + " ..."
else:
    result = s
print(result)