r, s = map(int, input().split())
n = int(input())

seats = []

for i in range(r):
    seats.append(["."] * s)

for i in range(n):
    data = input().split()

    if data[0] == "BOOK":
        row = ord(data[1]) - ord('A')
        start = int(data[2]) - 1
        count = int(data[3])

        if start + count > s:
            print("FAILED")

        elif "." * count != "".join(seats[row][start:start + count]):
            print("FAILED")

        else:
            for j in range(start, start + count):
                seats[row][j] = "X"

            print("BOOKED", data[1] + str(start + 1),
                  "to", data[1] + str(start + count))

    else:
        count = int(data[1])
        found = False

        for row in range(r):
            for start in range(s - count + 1):

                if "." * count == "".join(seats[row][start:start + count]):

                    for j in range(start, start + count):
                        seats[row][j] = "X"

                    name = chr(row + 65)

                    print("BEST", name + str(start + 1),
                          "to", name + str(start + count))

                    found = True
                    break

            if found:
                break

        if found == False:
            print("HOUSEFULL")

for i in range(r):
    print(chr(i + 65), "".join(seats[i]))