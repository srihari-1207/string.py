
# Check for Isogram
s = "lumberjacks"
s_lower = s.lower()
result = len(s_lower) == len(set(s_lower))
print(result)