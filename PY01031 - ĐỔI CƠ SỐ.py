t = int(input())

digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def convert_to_b(n, b):
    ans = ''
    while n != 0:
        ans = digits[n % b] + ans
        n //= b
    return ans

while t > 0:
    n, b = map(int, input().split())
    print(convert_to_b(n, b))
    t -= 1