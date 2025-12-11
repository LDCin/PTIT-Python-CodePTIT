t = int(input())

def count(n, d):
    count = 0
    factor = 1  # 1, 10, 100, 1000,...

    while factor <= n:
        lower = n % factor
        cur = (n // factor) % 10
        higher = n // (factor * 10)

        if d != 0:
            # Công thức chuẩn cho chữ số 1..9
            if cur > d:
                count += (higher + 1) * factor
            elif cur == d:
                count += higher * factor + (lower + 1)
            else:
                count += higher * factor
        else:
            # Công thức đặc biệt cho chữ số 0
            if higher == 0:
                # Hàng cao nhất -> không có số 0 đứng đầu
                factor *= 10
                continue

            if cur > 0:
                count += (higher - 1) * factor + factor
            elif cur == 0:
                count += (higher - 1) * factor + (lower + 1)
            else:
                count += (higher - 1) * factor

        factor *= 10

    return count


while t > 0:
    a, b = map(int, input().split())
    for i in range(0, 10):
        print(count(b, i) - count(a - 1, i), end=' ')
    print()
    t -= 1