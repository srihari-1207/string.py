# CamelCase to Snake_case
import re
s = "GeminiIsAwesome"
result = re.sub(r'(?<!^)(?=[A-Z])', '_', s).lower()
print(result)