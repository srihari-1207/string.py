# Check if String is a Valid Pangram
s = "The quick brown fox jumps over the lazy dog"
s_lower = s.lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"
result = all(letter in s_lower for letter in alphabet)
print(result)