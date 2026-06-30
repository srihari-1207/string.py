# Count Consonants
s = "Python 3.10!"
consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
count = sum(1 for char in s if char in consonants)
print(count)
