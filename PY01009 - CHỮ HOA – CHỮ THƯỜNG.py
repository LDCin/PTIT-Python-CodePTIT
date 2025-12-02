s = input()
up = 0
low = 0
for i in range(0, len(s), 1):
    if s[i].islower():
        low += 1
    else:
        up += 1
if low >= up:
    print(s.lower())
else:
    print(s.upper())