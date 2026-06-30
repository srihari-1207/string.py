# Find Longest Common Prefix
def longest_prefix(strings):
    if not strings:
        return ""
    for i in range(len(strings[0])):
        for s in strings[1:]:
            if i >= len(s) or s[i] != strings[0][i]:
                return strings[0][:i]
    return strings[0]

result = longest_prefix(['flower', 'flow', 'flight'])
print(result)