t = int(input())

ok = True
topic = {}
tmp = ''

for i in range(t):
    s = input()
    if ok:
        topic[s] = []
        tmp = s
        ok = False
    else:
        if s == "":
            ok = True
            continue
        topic[tmp].append(s)

for i in topic.keys():
    print(f"{i}: {len(topic[i])}")