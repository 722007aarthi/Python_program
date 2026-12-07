
n = int(input())
a = list(map(int, input().split()))

total = sum(a)

if total % n != 0:
    print(-1)

else:
    avg = total // n
    balance = 0
    moves = 0

    for i in range(n):
        balance += a[i] - avg
        moves += abs(balance)

    print(moves)
