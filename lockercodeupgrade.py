t = int(input())

for _ in range(t):
    original = input()
    s = list(original)

    i = len(s) - 2

    while i >= 0 and s[i] >= s[i + 1]:
        i -= 1

    if i == -1:
        print("NO UPGRADE")
    else:
        j = len(s) - 1

        while s[j] <= s[i]:
            j -= 1

        s[i], s[j] = s[j], s[i]

        left = i + 1
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

        new_code = "".join(s)

        difference = int(new_code) - int(original)

        print(new_code, difference)