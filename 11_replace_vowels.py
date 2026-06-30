# Replace Vowels with Special Character
s = "Alphabet"
vowels = "aeiouAEIOU"
result = ""
for char in s:
    if char in vowels:
        result += "*"
    else:
        result += char
print(result)