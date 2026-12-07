n = int(input())
a = input().split()

seen = {}
start = 0
maximum = 0
best_start = 0

for i in range(n):
    song = a[i].lower()

    if song in seen and seen[song] >= start:
        start = seen[song] + 1

    seen[song] = i

    length = i - start + 1

    if length > maximum:
        maximum = length
        best_start = start

print(maximum)

for i in range(best_start, best_start + maximum):
    print(a[i], end=" ")