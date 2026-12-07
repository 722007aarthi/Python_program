
n = int(input())
a = list(map(int, input().split()))

count = 1
maximum = 1
start = 1
temp = 1

for i in range(1, n):

    if a[i] > a[i - 1]:
        count += 1
    else:
        count = 1
        temp = i + 1

    if count > maximum:
        maximum = count
        start = temp

print(maximum, start)
