# Find Longest Word
s = "The quick brown fox jumps"
words = s.split()
longest = max(words, key=len)
print(longest)