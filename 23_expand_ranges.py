# Expand Shorthand Ranges
def expand_range(s):
    result = []
    parts = s.split(", ")
    for part in parts:
        if "-" in part:
            start, end = part.split("-")
            for i in range(int(start), int(end) + 1):
                result.append(str(i))
        else:
            result.append(part)
    return result

output = expand_range("1-5, a-c")
print(output)