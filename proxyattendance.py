
n = int(input())
a = list(map(int, input().split()))

seen = []
proxy = 0

for i in a:

    if i < 1 or i > n or i in seen:
        proxy += 1
    else:
        seen.append(i)

absent = []

for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)
