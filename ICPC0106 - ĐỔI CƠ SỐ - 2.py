t = int(input())

h = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def convert_to_b(n, b):
    ans = ""
    while n != 0:
        ans = str(h[n % b]) + ans
        n //= b
    return ans

while t > 0:
    b = int(input())
    n = int(input(), 2)
    print(convert_to_b(n, b))
    t -= 1