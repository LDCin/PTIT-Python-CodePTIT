import sys

sentences = sys.stdin.readlines()

for i in sentences:
    words = list(i.split())
    ok = False
    for j in range(len(words)):
        if j == 0:
            print(words[j].capitalize(), end='')
        elif words[j] in "!?.":
            ok = True
            print(words[j], end='')
        elif words[j][-1] in "!?.":
            ok = True
            print(" " + words[j].lower(), end='')
        else:
            print(" " + words[j].lower(), end='')
    if not ok:
        print('.', end='')
    print()