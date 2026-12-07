
t = int(input())

for _ in range(t):
    n = int(input())
    start = n

    while True:
        n = (n + 1) % 1000000
        s = str(n).zfill(6)

        i = 0
        j = 5

        while i < j and s[i] == s[j]:
            i += 1
            j -= 1

        if i >= j:
            print(s, (n - start) % 1000000)
            break
