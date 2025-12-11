email = []

with open("CONTACT.in", "r", encoding="utf-8") as f:
    for i in f.readlines():
        email.append(i.strip())

ans = set()
for i in email:
    tmp = i.split("@")[0].lower() + "@" + i.split("@")[1].lower()
    ans.add(tmp)

a = sorted(ans)
for i in a:
    print(i)