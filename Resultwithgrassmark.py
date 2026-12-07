n = int(input())

topper = "none"
highest = -1

for i in range(n):
    data = input().split()

    name = data[0]
    marks = list(map(int, data[1:]))

    fail = 0
    position = -1

    for j in range(5):
        if marks[j] < 35:
            fail += 1
            position = j

    grace = False

    if fail == 1 and marks[position] >= 30:
        marks[position] = 35
        grace = True

    total = sum(marks)

    if fail == 0 or grace:
        if grace:
            print(name + ": Total", total, "PASS (Grace)")
        else:
            print(name + ": Total", total, "PASS")

        if total > highest:
            highest = total
            topper = name

    else:
        print(name + ": Total", total, "FAIL")

print("Topper:", topper)