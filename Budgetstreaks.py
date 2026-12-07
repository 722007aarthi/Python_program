n, b = map(int, input().split())
a = list(map(int, input().split()))

prefix = 0
count = 0
longest = 0

seen = {0: [1, 0]}

for i in range(n):
    prefix += a[i]
    need = prefix - b

    if need in seen:
        count += seen[need][0]

        length = i + 1 - seen[need][1]

        if length > longest:
            longest = length

    if prefix in seen:
        seen[prefix][0] += 1
    else:
        seen[prefix] = [1, i + 1]

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)