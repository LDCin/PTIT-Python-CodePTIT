t = int(input())

while t > 0:
     s = input()
     sum = 0
     pro = 1
     ok = False
     for i in range(0, len(s)):
         if i % 2 != 0:
             sum += int(s[i])
         else:
             if s[i] != '0':
                 pro *= int(s[i])
                 ok = True
     if not ok:
         print(0, end = ' ')
     else:
         print(pro, end = ' ')
     print(sum)
     t -= 1