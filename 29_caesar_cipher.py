# Caesar Cipher Encryption
s = "abc"
shift = 3
result = ""
for char in s:
    if char.isalpha():
        if char.isupper():
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
    else:
        result += char
print(result)