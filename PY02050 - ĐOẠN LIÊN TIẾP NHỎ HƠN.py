t = int(input())

while t > 0:
    n = int(input())

    a = list(map(int, input().split()))

    st = []
    ans = [0] * n

    for i in range(len(a)):
        while st and a[st[-1]] <= a[i]:
            st.pop()

        if not st:
            ans[i] = i + 1
        else:
            ans[i] = i - st[-1]

        st.append(i)

    print(*ans)

    t -= 1

