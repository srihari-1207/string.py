# Valid Parentheses
s = "()[]{}"
stack = []
pairs = {'(': ')', '{': '}', '[': ']'}
result = True
for char in s:
    if char in pairs:
        stack.append(char)
    else:
        if not stack or pairs[stack.pop()] != char:
            result = False
            break
result = result and len(stack) == 0
print(result)