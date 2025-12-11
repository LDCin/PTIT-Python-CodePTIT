import re

print(*sorted(set(re.findall("\\d\\d", input()))))