# Masking Sensitive Data
s = "123456789012"
masked = "#" * (len(s) - 4) + s[-4:]
print(masked)