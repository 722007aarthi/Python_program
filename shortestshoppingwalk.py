s = input()

total = len(set(s))

left = 0
count = {}
minimum = len(s)
start = 0

for right in range(len(s)):
    ch = s[right]

    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

    while len(count) == total:
        length = right - left + 1

        if length < minimum:
            minimum = length
            start = left

        first = s[left]
        count[first] -= 1

        if count[first] == 0:
            del count[first]

        left += 1

print(minimum, start + 1)
print(s[start:start + minimum])